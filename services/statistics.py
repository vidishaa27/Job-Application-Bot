class Statistics:

    def __init__(self):
        self.sent = 0
        self.duplicates = 0
        self.errors = 0

    def email_sent(self):
        self.sent += 1

    def duplicate_found(self):
        self.duplicates += 1

    def error_occurred(self):
        self.errors += 1

    def total_processed(self):
        return self.sent + self.duplicates + self.errors

    def success_rate(self):

        total = self.total_processed()

        if total == 0:
            return 0

        return round((self.sent / total) * 100, 2)

    def print_report(self):

        print("\n===================================")
        print("📊 JOB APPLICATION REPORT")
        print("===================================")

        print(f"Applications Sent : {self.sent}")
        print(f"Duplicates Skipped : {self.duplicates}")
        print(f"Errors : {self.errors}")
        print(f"Success Rate : {self.success_rate()}%")

        print("===================================")