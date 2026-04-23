import time, random

def transmit(msg):
    i = 0
    while i < len(msg):
        data = msg[i]
        chk = sum(ord(c) for c in data) % 256

        print(f"Sending frame {i+1}")

        time.sleep(1)

        recv_chk = chk if random.random() > 0.2 else chk + 1

        if recv_chk == chk:
            print(f"Frame {i+1} received successfully: {data}")
            print("ACK sent\n")
            i += 1
        else:
            print(f"Frame {i+1} failed checksum, retransmitting...\n")

transmit("hi")