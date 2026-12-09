cap = int(input("Enter the bucket size: "))
process = int(input("Enter the processing rate: "))
nsec = int(input("Enter the number of seconds you want to simulate: "))

inp = []

for i in range(nsec):
    packet = int(input(f"Enter the size of the packet entering at {i+1} sec: "))
    inp.append(packet)

count = 0
drop = 0

print("\nSecond | Packet Received | Packet Sent | Packet Left | Dropped")
print("--------------------------------------------------------------")

for i in range(nsec):
    count += inp[i]

    if count > cap:
        drop = count - cap
        count = cap

    mini = min(count, process)

    print(i+1, "\t", inp[i], "\t\t", mini, "\t\t", end="")

    count -= mini

    print(count, "\t\t", drop)

    drop = 0

while count != 0:
    i += 1

    if count > cap:
        drop = count - cap
        count = cap

    mini = min(count, process)

    print(i+1, "\t", 0, "\t\t", mini, "\t\t", end="")

    count -= mini

    print(count, "\t\t", drop)

    drop = 0
