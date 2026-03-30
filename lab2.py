class Bankers:
    def __init__(self, processes, resources, allocation, maximum, available):
        self.p = processes
        self.r = resources
        self.alloc = allocation
        self.max = maximum
        self.avail = available
        self.need = [[0]*resources for _ in range(processes)]

    def calculate_need(self):
        for i in range(self.p):
            for j in range(self.r):
                self.need[i][j] = self.max[i][j] - self.alloc[i][j]

    def is_safe(self):
        work = self.avail[:]
        finish = [False] * self.p
        safe_seq = []

        while len(safe_seq) < self.p:
            found = False
            for i in range(self.p):
                if not finish[i]:
                    if all(self.need[i][j] <= work[j] for j in range(self.r)):
                        for j in range(self.r):
                            work[j] += self.alloc[i][j]
                        safe_seq.append(f"P{i}")
                        finish[i] = True
                        found = True
            if not found:
                return False, []

        return True, safe_seq


# INPUT
p = int(input("Enter number of processes: "))
r = int(input("Enter number of resources: "))

allocation = []
maximum = []

print("Enter Allocation Matrix:")
for i in range(p):
    allocation.append(list(map(int, input().split())))

print("Enter Maximum Matrix:")
for i in range(p):
    maximum.append(list(map(int, input().split())))

available = list(map(int, input("Enter Available Resources: ").split()))

# RUN
b = Bankers(p, r, allocation, maximum, available)
b.calculate_need()

print("\nNeed Matrix:")
for row in b.need:
    print(row)

safe, seq = b.is_safe()

if safe:
    print("\nSystem is in SAFE state")
    print("Safe Sequence:", " -> ".join(seq))
else:
    print("\nSystem is in UNSAFE state")