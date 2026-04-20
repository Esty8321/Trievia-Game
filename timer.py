import time


class Timer: 
    def __enter__(self):
        self.start_time = time.time()
        return self
    
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.time()
        elapsed = end_time - self.start_time
        
        print(f"[Time: {elapsed:.2f}s]")
        
        
# print("Question 1:")

# with Timer():
#     answer = input("Choose option: ")
        


