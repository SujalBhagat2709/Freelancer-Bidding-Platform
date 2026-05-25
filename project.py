class Project:

    def __init__(self, title, budget):

        self.title = title
        self.budget = budget
        self.bids = []

    def add_bid(self, freelancer, amount):

        bid = {
            "freelancer": freelancer,
            "amount": amount
        }

        self.bids.append(bid)

        return "Bid Submitted"


if __name__ == "__main__":

    title = input("Project Title: ")
    budget = int(input("Budget: "))

    project = Project(title, budget)

    print("Project Created")
    print(project.title)