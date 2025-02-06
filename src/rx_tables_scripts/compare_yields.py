'''
Script used to compare yields between Run1/2 and Run3
'''
import os
import glob
import json
from importlib.resources import files

import pandas as pnd
import dmu.pdataframe.utilities as put
from rx_tables.table_loader import TableLoader

# ---------------------------------
def _get_bin(path : str) -> float:
    dir_name = os.path.dirname(path)
    q2_bin   = os.path.basename(dir_name)

    if q2_bin not in ['low', 'central', 'high']:
        raise ValueError(f'Cannot find q2 bin in: {path}')

    return q2_bin
# ---------------------------------
def _get_yield(path : str) -> int:
    with open(path, encoding='utf-8') as ifile:
        d_par = json.load(ifile)

    [nsig, _ ] = d_par['nsignal']

    return int(nsig)
# ---------------------------------
def _get_run3_yields_df() -> pnd.DataFrame:
    json_wc = files('rx_fitter_data').joinpath('rare_fit/v1/rk_mm/data/**/*.json')
    json_wc = str(json_wc)
    l_json  = glob.glob(json_wc, recursive=True)
    d_yield = { _get_bin(path) : [_get_yield(path), 0] for path in l_json }

    df       = pnd.DataFrame(d_yield)
    df['q2'] = ['N_mm', 'N_ee']
    df       = df.set_index('q2')

    return df.T
# ---------------------------------
def _format_run12(df : pnd.DataFrame) -> pnd.DataFrame:
    df = df[df.Analysis == 'rk']
    df = df.drop(columns=['Err_mm', 'Err_ee', 'Analysis', 'Trigger', 'Run'], axis=1)
    df = df.groupby('q2', as_index=True)[['N_mm', 'N_ee']].sum()

    df.loc['high'] = [1518, 290]

    return df
# ---------------------------------
def _get_df(kind : str) -> pnd.DataFrame:
    if kind == 'Run12':
        obj = TableLoader(path='run12/rare_yields.csv')
        df  = obj.get_df()
        return _format_run12(df)

    if kind == 'Run3':
        return _get_run3_yields_df()

    raise ValueError(f'Invalid kind of dataframe: {kind}')
# ---------------------------------
def main():
    '''
    Starts here
    '''
    df_3  = _get_df(kind='Run3' )
    df_12 = _get_df(kind='Run12')

    sr_yld_12 = df_12.N_mm
    sr_yld_3  = df_3.N_mm

    df_cmp = pnd.DataFrame({'Run12': sr_yld_12, 'Run3' : sr_yld_3})
    put.df_to_tex(df_cmp, './yields_comparison.tex', hide_index=False)
# ---------------------------------
if __name__ == '__main__':
    main()
