import time
import threading

def thread1():
    print('start : thread1')
    for i in range(10):
        time.sleep(1)
        print(f'thread1 : {i}回目')
        
def thread2(second, times, massage):
    print('start : thread2')
    for i in range(10):
        time.sleep(3)
        print(f'thread2 : {massage}')
        
if __name__ == '__main__':
    t1 = threading.Thread(target=thread1)
    t2 = threading.Thread(target=thread2, args=(1, 20, 'Hello'))
    t3 = threading.Thread(target=thread2, args=(1, 20, 'world'))
    
    
    t1.start()
    t2.start()

    for i in range(10):
        time.sleep(5)
        print(f'main : {i}回目')