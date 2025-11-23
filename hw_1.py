from queue import Queue
import time

requests_queue = Queue()
request_id = 1  

def generate_request():
    global request_id
    request = f"Request #{request_id}"
    requests_queue.put(request)
    print(f"[+] Created: {request}")
    request_id += 1

def process_request():
    if not requests_queue.empty():
        request = requests_queue.get()
        print(f"[✔] Processed: {request}")
    else:
        print("[!] The queue is empty, nothing to process.")

def main():
    print("=== REQUEST PROCESSING SYSTEM ===")
    print("1 — create a new request")
    print("2 — process a request")
    print("3 — exit")

    while True:
        choice = input("\nChoose an action: ")

        if choice == "1":
            generate_request()
        elif choice == "2":
            process_request()
        elif choice == "3":
            print("Exiting the program...")
            break
        else:
            print("Unknown command. Please try again.")

if __name__ == "__main__":
    main()
