from queue import Queue
import sys
import random
import time
import uuid


def generate_request(queue: Queue):
    print("Add a request")
    queue.put({
        "id": uuid.uuid4(),
        "priority": random.randint(1, 4),
        "description": "Request random".lower()
    })


def process_request(queue: Queue):
    if not queue.empty():
        request = queue.get()

        print(
            f"Handling the {request["id"]}!!!")

        time.sleep(random.uniform(0.5, 1.5))

        print(
            f"Succeded the {request["id"]}!!!")
        pass
    else:
        print("Empty queue!")


def main_program_logic():
    queue = Queue()

    while True:
        time.sleep(1)
        try:
            if random.choice([True, False]):
                generate_request(queue)
            if random.choice([True, False, True]):
                process_request(queue)
        except KeyboardInterrupt:
            print("\nCtrl+C detected. Exiting gracefully...")
            sys.exit(0)


if __name__ == "__main__":
    main_program_logic()
