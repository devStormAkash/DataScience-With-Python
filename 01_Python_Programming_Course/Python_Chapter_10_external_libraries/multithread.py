import threading
import time
from concurrent.futures import ThreadPoolExecutor

def func(s):
    time.sleep(s)
    print(f"sleeping for {s}s time")
    return s

def thdead_test():
    # Normal call
    time1 = time.perf_counter()
    func(4)    
    func(3)    
    func(2)    
    func(1)    
    time2 = time.perf_counter()
    print(time2-time1)    
    # After multithreading
    t1 = threading.Thread(target=func, args=[4]) 
    t2 = threading.Thread(target=func, args=[3])    
    t3 = threading.Thread(target=func, args=[2])    
    t4 = threading.Thread(target=func, args=[1])    

    time3 = time.perf_counter()
    t1.start() # Here the programme throw the 4 function in back ground then proceed  to next part of code and the functions got execute by themeself according to sleep time
    t2.start()
    t3.start()
    t4.start()

    # t1.join()
    # t2.join()
    # t3.join()
    # t4.join()


    time4 = time.perf_counter()
    print()
    print(time4-time3)

# Threadpool executor from concurrent.futures
def thread_pooling():
    with ThreadPoolExecutor() as executor:
        '''         
            future1 = executor.submit(func,4)
            future2 = executor.submit(func,3)
            future3 = executor.submit(func,2)
            future4 = executor.submit(func,1)
            
            print(future1.result())

            print(future2.result())

            print(future3.result())

            print(future4.result())
        
        '''
        l = [1,4,2,3,5]
        results = executor.map(func,l)
        for result in results :
            print(result)


thread_pooling()