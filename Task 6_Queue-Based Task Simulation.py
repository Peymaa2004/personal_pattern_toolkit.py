#Task 6: Queue-Based Task Simulation

def process_keyword_queue(keyword):
    queue = list(keyword)
    print("Queue Processing:")
    while queue:
        ch = queue.pop(0)
        print(f"Processing: Analyze {ch}")

process_keyword_queue("Peyma")