# ==========================================
#  Hospital Patient Queue Management System
# ==========================================


# -----------------------------------------
#  PATIENT CLASS
# -----------------------------------------
class Patient:
    def __init__(self, patient_id, name, age, disease, priority):
        self.id = patient_id
        self.name = name
        self.age = age
        self.disease = disease
        self.priority = priority
        self.next = None  # link used by the queue

    def display_info(self):
        print(f"  ID       : {self.id}")
        print(f"  Name     : {self.name}")
        print(f"  Age      : {self.age}")
        print(f"  Disease  : {self.disease}")
        print(f"  Priority : {self.priority}")


# -----------------------------------------
#  QUEUE CLASS (FIFO, linked list)
# -----------------------------------------
class PatientQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, patient):
        patient.next = None
        if self.rear is None:
            self.front = self.rear = patient
        else:
            self.rear.next = patient
            self.rear = patient
        print(f"  [+] {patient.name} added to waiting queue.")

    def dequeue(self):
        if self.front is None:
            print("  Queue is empty. No patients waiting.")
            return None
        called = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        called.next = None
        return called

    def remove(self, patient_id):
        """Remove a specific patient from the queue (used on discharge)."""
        prev, curr = None, self.front
        while curr is not None:
            if curr.id == patient_id:
                if prev is None:
                    self.front = curr.next
                else:
                    prev.next = curr.next
                if curr is self.rear:
                    self.rear = prev
                curr.next = None
                return True
            prev, curr = curr, curr.next
        return False

    def view_queue(self):
        if self.front is None:
            print("  No patients in the queue.")
            return
        print("  Position | ID   | Name             | Priority")
        print("  ---------+------+------------------+---------")
        temp = self.front
        pos = 1
        while temp is not None:
            print(f"     {pos}      | {temp.id} | {temp.name:<17}| {temp.priority}")
            temp = temp.next
            pos += 1


# -----------------------------------------
#  HOSPITAL SYSTEM CLASS
# -----------------------------------------
class HospitalSystem:
    def __init__(self):
        self.patients = {}          # id -> Patient
        self.next_id = 1001
        self.waiting_queue = PatientQueue()

    # ---------- helpers ----------
    @staticmethod
    def read_int(prompt):
        while True:
            try:
                return int(input(prompt).strip())
            except ValueError:
                print("  Please enter a valid number.")

    # ---------- operations ----------
    def register_patient(self):
        name = input("\n  Enter Name     : ").strip()
        age = self.read_int("  Enter Age      : ")
        disease = input("  Enter Disease  : ").strip()
        priority = input("  Priority (Normal / Urgent): ").strip().capitalize()

        if priority not in ("Urgent", "Normal"):
            priority = "Normal"

        patient = Patient(self.next_id, name, age, disease, priority)
        self.next_id += 1
        self.patients[patient.id] = patient

        print(f"\n  [OK] Patient registered. ID: {patient.id}")
        self.waiting_queue.enqueue(patient)

    def search_by_id(self, patient_id):
        return self.patients.get(patient_id)

    def search_by_name(self, name):
        for p in self.patients.values():
            if p.name.lower() == name.lower():
                return p
        return None

    def search_patient(self):
        print("\n  Search by:\n  1. ID\n  2. Name")
        choice = self.read_int("  Choice: ")

        if choice == 1:
            pid = self.read_int("  Enter Patient ID: ")
            p = self.search_by_id(pid)
        elif choice == 2:
            name = input("  Enter Patient Name: ").strip()
            p = self.search_by_name(name)
        else:
            print("  Invalid choice.")
            return

        if p:
            print("\n  Patient Found:")
            p.display_info()
        else:
            print("  Patient not found.")

    def update_patient(self):
        pid = self.read_int("\n  Enter Patient ID to update: ")
        p = self.search_by_id(pid)
        if p is None:
            print("  Patient not found.")
            return

        print(f"  Current Disease : {p.disease}")
        p.disease = input("  New Disease     : ").strip()
        print(f"  Current Priority: {p.priority}")
        new_priority = input("  New Priority (Normal / Urgent): ").strip().capitalize()
        p.priority = new_priority if new_priority in ("Urgent", "Normal") else "Normal"
        print("  [OK] Patient record updated.")

    def discharge_patient(self):
        pid = self.read_int("\n  Enter Patient ID to discharge: ")
        p = self.patients.pop(pid, None)
        if p is None:
            print("  Patient not found.")
            return

        # also take them out of the waiting queue if still waiting
        self.waiting_queue.remove(pid)
        print(f"  [OK] Patient {p.name} discharged.")

    def call_next_patient(self):
        print("\n  Calling next patient...")
        p = self.waiting_queue.dequeue()
        if p:
            print(f"  [->] Now serving: {p.name} "
                  f"(ID: {p.id}, Priority: {p.priority})")

    def view_waiting_queue(self):
        print("\n  -- Current Waiting List --")
        self.waiting_queue.view_queue()


# -----------------------------------------
#  MAIN MENU
# -----------------------------------------
def main():
    hospital = HospitalSystem()

    print("\n  ============================================")
    print("    Hospital Patient Queue Management System ")
    print("  ============================================")

    actions = {
        1: hospital.register_patient,
        2: hospital.search_patient,
        3: hospital.update_patient,
        4: hospital.discharge_patient,
        5: hospital.view_waiting_queue,
        6: hospital.call_next_patient,
    }

    while True:
        print("\n  -- MAIN MENU --")
        print("  1.  Register New Patient")
        print("  2.  Search Patient")
        print("  3.  Update Patient Record")
        print("  4.  Discharge Patient")
        print("  5.  View Waiting Queue")
        print("  6.  Call Next Patient")
        print("  0.  Exit")

        choice = HospitalSystem.read_int("\n  Enter choice: ")
        print()

        if choice == 0:
            print("  Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("  Invalid choice. Try again.")


if __name__ == "__main__":
    main()
