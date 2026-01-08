import random
from enum import Enum

# -------------------------
# Disease States
# -------------------------
class State(Enum):
    S = 0  # Susceptible
    E = 1  # Exposed
    A = 2  # Asymptomatic
    I = 3  # Infected
    R = 4  # Recovered
    D = 5  # Dead


# -------------------------
# Person Agent
# -------------------------
class Person:
    def __init__(self, region):
        self.state = State.S
        self.region = region
        self.days_in_state = 0
        self.vaccinated = False


# -------------------------
# Pandemic Simulator
# -------------------------
class PandemicSimulator:
    def __init__(self,
                 population=1000,
                 regions=3,
                 initial_infected=10,
                 icu_beds=30,
                 vaccines_per_day=40):

        self.population = population
        self.regions = regions
        self.icu_beds = icu_beds
        self.vaccines_per_day = vaccines_per_day

        self.people = [Person(region=random.randint(0, regions - 1))
                       for _ in range(population)]

        for i in random.sample(self.people, initial_infected):
            i.state = State.I

        self.day = 0

        # Parameters (can be tuned later)
        self.infection_prob = 0.03
        self.incubation_days = 4
        self.recovery_days = 7
        self.death_prob = 0.02

        self.history = {
            "S": [],
            "E": [],
            "A": [],
            "I": [],
            "R": [],
            "D": []
        }

    # -------------------------
    # Count current states
    # -------------------------
    def count_states(self):
        counts = {s.name: 0 for s in State}
        for p in self.people:
            counts[p.state.name] += 1
        return counts

    # -------------------------
    # Infection Spread
    # -------------------------
    def spread_infection(self):
        infected_people = [p for p in self.people if p.state in [State.A, State.I]]

        for person in self.people:
            if person.state == State.S and not person.vaccinated:
                for inf in infected_people:
                    if inf.region == person.region:
                        if random.random() < self.infection_prob:
                            person.state = State.E
                            person.days_in_state = 0
                            break

    # -------------------------
    # Disease Progression
    # -------------------------
    def update_health_states(self):
        icu_used = 0

        for person in self.people:
            person.days_in_state += 1

            if person.state == State.E and person.days_in_state >= self.incubation_days:
                person.state = State.A if random.random() < 0.5 else State.I
                person.days_in_state = 0

            elif person.state == State.I:
                if icu_used < self.icu_beds:
                    icu_used += 1
                    effective_death_prob = self.death_prob
                else:
                    effective_death_prob = self.death_prob * 3  # ICU overflow

                if random.random() < effective_death_prob:
                    person.state = State.D
                elif person.days_in_state >= self.recovery_days:
                    person.state = State.R

            elif person.state == State.A and person.days_in_state >= self.recovery_days:
                person.state = State.R

    # -------------------------
    # Vaccination (simple policy)
    # -------------------------
    # def vaccinate(self):
    #     candidates = [p for p in self.people if p.state == State.S]
    #     for p in random.sample(candidates, min(len(candidates), self.vaccines_per_day)):
    #         p.vaccinated = True

    # -------------------------
    # One Simulation Step (One Day)
    # -------------------------

    def apply_vaccines(self, vaccines_per_region):
        for region, count in enumerate(vaccines_per_region):
            candidates = [
                p for p in self.people
                if p.state == State.S and p.region == region
            ]
            for p in random.sample(candidates, min(len(candidates), count)):
                p.vaccinated = True

    def step(self):
        self.day += 1
        self.spread_infection()
        self.update_health_states()
        # self.vaccinate()

        counts = self.count_states()
        for k in self.history:
            self.history[k].append(counts[k])
