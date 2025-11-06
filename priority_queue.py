

import heapq
import time

# -----------------------
# Task Representation
# -----------------------
class Task:
    def __init__(self, task_id, priority, arrival_time, deadline):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

    def __lt__(self, other):
        # For max-heap behavior, reverse the comparison
        return self.priority > other.priority

    def __repr__(self):
        return f"Task(ID={self.task_id}, Priority={self.priority}, Deadline={self.deadline})"


# -----------------------
# Priority Queue Implementation
# -----------------------
class PriorityQueue:
    def __init__(self):
        self.heap = []

    def insert(self, task):
        heapq.heappush(self.heap, task)

    def extract_max(self):
        if not self.is_empty():
            return heapq.heappop(self.heap)
        return None

    def increase_priority(self, task_id, new_priority):
        """Increase priority of a task and rebuild heap."""
        for task in self.heap:
            if task.task_id == task_id:
                task.priority = new_priority
                break
        heapq.heapify(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def __repr__(self):
        return str(self.heap)


# -----------------------
# Task Scheduling Simulation
# -----------------------
def simulate_scheduler():
    pq = PriorityQueue()

    tasks = [
        Task("T1", 5, arrival_time=0, deadline=10),
        Task("T2", 2, arrival_time=1, deadline=8),
        Task("T3", 8, arrival_time=2, deadline=6),
        Task("T4", 3, arrival_time=3, deadline=12),
    ]

    # Insert tasks
    print("Inserting tasks into the Priority Queue:")
    for t in tasks:
        pq.insert(t)
        print(f"Inserted {t}")

    print("\nCurrent Queue:", pq)

    # Extract tasks by highest priority
    print("\nExtracting tasks in order of priority:")
    while not pq.is_empty():
        task = pq.extract_max()
        print(f"Executing {task}")

    # Demonstrate priority update
    pq.insert(Task("T5", 1, 4, 10))
    pq.insert(Task("T6", 4, 5, 9))
    print("\nBefore priority increase:", pq)
    pq.increase_priority("T5", 7)
    print("After priority increase:", pq)

if __name__ == "__main__":
    simulate_scheduler()



