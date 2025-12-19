import time

def time_diff(msg: str, t0: float) -> float:
    '''
    time_diff の Docstring
    
    :param msg: checkpointの説明
    :type msg: str
    :param t0: 開始時間（time.perf_counter()の戻り値）
    :type t0: float
    :return: 現在時間（time.perf_counter()の戻り値）
    :rtype: float
    '''
    t1 = time.perf_counter() 
    print(f'{msg}: {t1 - t0:.3f}s') 
    return t1