from multiprocessing import Pool
def worker(_):
    print("Hi")
with Pool(4) as p:
    p.map(worker, range(6))
