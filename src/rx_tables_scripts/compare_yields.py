'''
Script used to compare yields between Run1/2 and Run3
'''
import pandas as pnd
from rx_tables.table_loader import TableLoader

# ---------------------------------
def _get_run3_yields_df() -> pnd.DataFrame:
    pass
# ---------------------------------
def _format_run12(df : pnd.DataFrame) -> pnd.DataFrame:
    df = df[df.Analysis == 'rk']
    df = df.drop(columns=['Err_mm', 'Err_ee'], axis=1)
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
    df_12 = _get_df(kind='Run12')

    print(df_12)

    return
    df_3  = _get_df(kind='Run3' )

    sr_yld_12 = df_12.yields
    sr_yld_3  = df_3.yields

    df_cmp = pnd.DataFrame({'Run12': sr_yld_12, 'Run3' : sr_yld_3})
    print(df_cmp)
# ---------------------------------
if __name__ == '__main__':
    main()
