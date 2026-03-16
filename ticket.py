# Streamlining Ticket Assignment for Efficient Support Operations
# Simple Ticket Assignment System

class Ticket:
    def _init_(self, ticket_id, issue, priority):
        self.ticket_id = ticket_id
        self.issue = issue
        self.priority = priority
        self.assigned_agent = None

class SupportAgent:
    def _init_(self, name):
        self.name = name
        self.assigned_tickets = []

    def assign_ticket(self, ticket):
        self.assigned_tickets.append(ticket)
        ticket.assigned_agent = self.name


class TicketAssignmentSystem:
    def _init_(self):
        self.tickets = []
        self.agents = []

    def add_ticket(self, ticket):
        self.tickets.append(ticket)

    def add_agent(self, agent):
        self.agents.append(agent)

    def assign_tickets(self):
        agent_index = 0
        for ticket in self.tickets:
            agent = self.agents[agent_index]
            agent.assign_ticket(ticket)
            agent_index = (agent_index + 1) % len(self.agents)

    def display_assignments(self):
        for agent in self.agents:
            print(f"\nAgent: {agent.name}")
            for ticket in agent.assigned_tickets:
                print(f"  Ticket ID: {ticket.ticket_id}, Issue: {ticket.issue}, Priority: {ticket.priority}")


# Main Program
if _name_ == "_main_":
    
    system = TicketAssignmentSystem()

    # Add support agents
    system.add_agent(SupportAgent("Agent A"))
    system.add_agent(SupportAgent("Agent B"))
    system.add_agent(SupportAgent("Agent C"))

    # Add tickets
    system.add_ticket(Ticket(1, "Login issue", "High"))
    system.add_ticket(Ticket(2, "Password reset", "Medium"))
    system.add_ticket(Ticket(3, "Software installation", "Low"))
    system.add_ticket(Ticket(4, "Network problem", "High"))
    system.add_ticket(Ticket(5, "Email not working", "Medium"))

    # Assign tickets
    system.assign_tickets()

    # Display results
    system.display_assignments()
