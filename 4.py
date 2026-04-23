import random

def gbn(total, win):
    base = 0
    while base < total:
        print(f"\nSender Window: {list(range(base, min(base+win, total)))}")

        for i in range(base, min(base+win, total)):

            if random.random() < 0.3:
                print(f"Frame {i} lost")
                print("Timeout! Resending window...")
                break

            print(f"Receiver: Got frame {i}")
            base += 1

gbn(8, 2)