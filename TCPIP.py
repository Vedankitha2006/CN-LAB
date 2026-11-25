
def min_val(x, y):
    if x < y:
        return x
    else:
        return y


def main():
    drop = 0
    count = 0

    cap = int(input("Enter the bucket size:\n"))
    process = int(input("Enter the processing rate:\n"))
    nsec = int(input("Enter the number of seconds to simulate:\n"))

    inp = []

    for i in range(nsec):
        packet = int(input(f"Enter the packet size at {i + 1} sec:\n"))
        inp.append(packet)

    print("\nSecond | Received | Sent | Left | Dropped")
    print("------------------------------------------")

    for i in range(nsec):
        count += inp[i]

        if count > cap:
            drop = count - cap
            count = cap

        print(f"{i + 1}\t{inp[i]}\t", end="")

        mini = min_val(count, process)

        print(f"{mini}\t", end="")

        count = count - mini

        print(f"{count}\t{drop}")

        drop = 0

    while count != 0:
        print(f"{i + 2}\t0\t", end="")

        mini = min_val(count, process)

        print(f"{mini}\t", end="")

        count = count - mini

        print(f"{count}\t{drop}")

        drop = 0
        i += 1


main()
