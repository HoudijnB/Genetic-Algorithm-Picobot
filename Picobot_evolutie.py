# Wat moet het allemaal kunnen

# # Klasse Program

# # Functies
# V # Randomize: Schrijf 9 willekeurige, maar geldige, regels voor 5 toestanden + omgeving

# V # Functie __repr__ die alle regels van het programma afdrukt

# V # get_move: functie die op basis van huidige toestand en omgeving met regels een verplaatsing en nieuwe toestand geeft

# V # Mutate: Functie die zorgt voor random mutatie van een regel: moet geldig en niet dezelfde regel zijn

# V # crossover: Paren, creëert kind met regels voor 2 toestanden van één en voor 3 toestanden van andere ouder
    # Generaties blijven even groot, dus 'reproductiegetal' van 2 (zit in functie genetic algorithm?)


# # Klasse World

# Bevat 2D-lijst met 23×23 vakjes, MUREN en de positie en toestand van Picobot

# # Functies
# V # __repr__ geeft veld met picobot en muren terug. Apart karakter 'o' voor al bezochte vakjes

# V # get_current_surroundings geeft omgeving van picobot in de vorm 'xxWx' GEEN * teken

# V # step: zet picobot 1 stap en update de waardes voor positie van picobot en 'o' vakjes in veld

# V run: krijgt aantal stappen mee dat moet uitgevoerd worden

# V # fraction_visited_cells geeft fractie van bezochte cellen ('o') incl. picobot zelf terug. = fitness score

# # Overige functies
# V # Krijgt als input grootte populatie en geeft dat aantal programma's met 5 × 9 willekeurige regels terug
    # gebruikt voor meerdere objecten van Program de functie randomize

# V # Fitness score bepalen van 0 - 1

# V # Hoofdfunctie genetic algorithm

import random as rn

# Definieer globale constanten (aantal vakjes, muren etc)

HEIGHT = 25
WIDTH = 25
NUM_STATES = 5
NUM_STEPS = 800
POPUL_SIZE = 200
NUM_GENERATIONS = 20
NUM_TRIALS = 40
MUTATE = 3          #aantal mutaties = 1/MUTATE van popul_size

class Program():
    
    def __init__(self):
        self.rules = {}
    
    def __repr__(self):
        keys = list(self.rules.keys())
        sorted_keys = sorted(keys)
        print_string = ""
        for rule in sorted_keys:    
            add = f"{rule[0]} {rule[1]} -> {self.rules[rule][0]} {self.rules[rule][1]}\n"
            print_string += add
        return print_string
    
    def randomize(self):
        """
        Creëert willekeurige regels voor Picobot als dicitonary van tuples
        in de vorm "{("state, surroundings"):("direction, new state")]}
        """
        # Welke omgevingen mogelijk:
        # xxxx
        # NxWx (hoek)
        # Nxxx (rand)
        # NExx (hoek)
        # xExx (rand)
        # xExS ...
        # xxxS
        # xxWS
        # xxWx
        surroundings = ["xxxx","NxWx","Nxxx","NExx","xExx","xExS","xxxS","xxWS","xxWx"]
        
        # Creëer random regel voor toestanden 0 t/m (num_states-1) en elk van 9 bovenstaande toestanden:
        for n in range(NUM_STATES):
            for s in surroundings:
                direction = rn.choice(["N","E","W","S"])
                while direction in s:
                    direction = rn.choice(["N","E","W","S"])
                new_state = rn.choice([0,1,2,3,4])
                self.rules[(n,s)] = (direction, new_state)  # Maakt nieuw element in dictionary self.rules
    
    def get_move(self, state, surroundings):
        """
        Takes a state of Picobot as integer and its surroundings in "NEWS" form as a string
        and returns the corresponding next step as according to the dictionary of rules
        """
        return self.rules[(state, surroundings)]

    def mutate(self):
        """ Muteert random een regel uit self.rules van een programma
         naar een geldige regel die anders is dan de oude regel """

        # Selecteer een random regel
        keys = list(self.rules.keys())
        rule = rn.choice(keys)

        # Zorg dat regel geldig is volgens regels van randomize
        direction = rn.choice(["N","E","W","S"])
        while direction in rule[1]:
            direction = rn.choice(["N","E","W","S"])
        new_state = rn.choice([0,1,2,3,4])

        # Zorg dat regel niet oude regel blijft
        while direction == self.rules[rule][0] and new_state == self.rules[rule][1]:
            direction = rn.choice(["N","E","W","S"])
            while direction in rule[1]:
                direction = rn.choice(["N","E","W","S"])
            new_state = rn.choice([0,1,2,3,4])
        
        self.rules[rule] = (direction, new_state)
    
    def crossover(self, other):
        """ Neemt 2 programs en geeft sommige regels van de één en sommige van de ander
          aan een nieuw programma, child, en geeft vervolgens child terug """
        # kies toestand TOT EN MET welke regels van de 1e ouder worden overgenomen
        cutoff = rn.choice([1,2,3])
        
        # Sorteer sleutels self en other, niet zeker of dit nodig is
        keys_self = list(self.rules.keys())
        sorted_keys_self = sorted(keys_self)
        keys_other = list(other.rules.keys())
        sorted_keys_other = sorted(keys_other)

        # Maak een nieuw object van Program aan
        child = Program()

        # Voeg regels van toestanden t/m cutoff van self toe aan child.rules
        for rule in sorted_keys_self:
            if rule[0] <= cutoff:
                child.rules[(rule[0],rule[1])] = (self.rules[rule][0], self.rules[rule][1])
        # Voeg regels van toestanden hoger dan cutoff toe aan child.rules
        for rule in sorted_keys_other:
            if rule[0] > cutoff:
                child.rules[(rule[0],rule[1])] = (other.rules[rule][0], other.rules[rule][1])
    
        return child

class World():

    def __init__(self, initial_row, initial_col, program):
        self.prow = initial_row
        self.pcol = initial_col
        self.state = 0
        self.prog = program #Object of class Program
        self.room = [[' '] * WIDTH for row in range(HEIGHT)]
        # Voeg muren toe
        self.room[0] = ['W'] * WIDTH
        self.room[-1] = ['W'] * WIDTH
        for row in range(1, HEIGHT-1):
            self.room[row][0] = 'W'
            self.room[row][-1] = 'W'
        self.room[self.prow][self.pcol] = 'P'

    def __repr__(self):
        print_string = ""
        for i in range(HEIGHT):
            for j in range(WIDTH):
                print_string += f"{self.room[i][j]} "
            print_string += "\n"
        return print_string
    
    def get_current_surroundings(self):
        """ Bepaalt de omgeving van Picobot en geeft deze terug als string in de vorm "NEWS" """

        surr_list = ['x','x','x','x']    #Als lijst zodat elk element aan te passen
        # Voor elke richting: als vakje naast Picobot = 'W': verander karakter in string naar 'N/E/W/S'
        if self.room[self.prow-1][self.pcol] == 'W':
            surr_list[0] = 'N'
        if self.room[self.prow][self.pcol+1] == 'W':
            surr_list[1] = 'E'
        if self.room[self.prow][self.pcol-1] == 'W':
            surr_list[2] = 'W'
        if self.room[self.prow+1][self.pcol] == 'W':
            surr_list[3] = 'S'

        # Zet alle windrichtingen of 'x' uit de lijst om in een string en geef deze terug
        surrounding = ''
        for x in surr_list:
            surrounding += x
        return surrounding

    def step(self):
        """
        Neemt een beweging van het programma als input en gebruikt deze
         om de volgende positie en toestand van Picobot te bepalen
        """

        surroundings = self.get_current_surroundings()
        move = self.prog.get_move(self.state, surroundings)
        #Huidige positie van Picobot wordt gemarkeerd als 'verkend'
        self.room[self.prow][self.pcol] = 'o'

        #Picobot beweegt 1 stap in juiste richting
        if move[0] == 'N':
            self.prow -= 1
        elif move[0] == 'E':
            self.pcol += 1
        elif move[0] == 'S':
            self.prow += 1
        elif move[0] == 'W':
            self.pcol -= 1
        else:
            print("Invalid movement")

        #Nieuwe locatie Picobot gemarkeerd als 'P'
        self.room[self.prow][self.pcol] = 'P'
        #Nieuwe toestand
        self.state = move[1]

    def run(self, steps):
        """ Laat Picobot het aantal stappen doen opgegeven met steps """
        for r in range(steps):
            self.step()

    def fraction_visited_cells(self):
        """ Berekent de fractie van cellen in room die Picobot bezocht heeft """
        visited = 0
        for row in range(HEIGHT):
            for col in range(WIDTH):
                if self.room[row][col] == 'o' or self.room[row][col] == 'P':
                    visited += 1
        
        return visited/((HEIGHT-2)*(WIDTH-2))

# Overige functies

def create_population(POPUL_SIZE):
    """Creëert populatie van opgegeven aantal Picobots met willekeurige regels"""
    programs = []
    for r in range(POPUL_SIZE):
        program_r = Program()
        program_r.randomize()
        programs.append(program_r) #voegt elke keer het laatst gecreëerde programma toe

    return programs

def evaluate_fitness(program, trials, steps):
    """ Bepaalt voor een programma met aantal stappen in Picobot en aantal pogingen
    een fitness score op basis van de hoeveelheid bezette cellen """

    #Voer voor aantal pogingen "trials" een simulatie in World uit met aantal stappen "steps"
    fitnesses = []
    for t in range(trials):
        # Genereer random initiële positie Picobot
        init_row = rn.choice(range(1,HEIGHT-1))
        init_col = rn.choice(range(1,WIDTH-1))

        # Maak nieuw object aan zodat ruimte gewist
        simulation = World(init_row, init_col, program)
        simulation.run(steps)
        fitnesses.append(simulation.fraction_visited_cells())
    
    #Bereken gemiddelde fractie bezette cellen en geef dit terug
    fitness = sum(fitnesses)/trials
    return fitness

def save_to_file(filename, p):
    """Slaat de data van Program p
        op in een bestand filename"""
    f = open(filename, 'w')
    print(p, file=f)        # print het Picobot-programma met __repr__
    f.close()

# Hoofdfunctie

## De volgende stappen voor gen in Num_gens:

    # V # Geef [pop_size] programma's terug (met create_population)
    # V # Evalueer fitness van alle programma's en sla deze op in lijst van lijsten
    # V # Sorteer lijst op fitness
    # V # Bewaar Pop_size/10 programma's met hoogste fitness (hiermee verandert aantal autom. bij aanpassing POPUL_SIZE)
    # V # Print gemiddelde en hoogste fitness
    # V # Gebruik geselecteerde programma's als ouders om 0.9*pop_size kinderen te maken
        # ... # Kan ouders willekeurig kiezen maar kan ook anders (denk zo veel mogelijk variatie aan ouders gebruiken) of datingapp
    # V # Maak een aantal mutaties in kind-programma's (experimenteer hoe vaak)

    # V # Bewaar beste programma in een bestand (eerder?)

    # V # Kinderen maken niet in laatste generatie?
    # V # EIND: print het beste programma na de laatste generatie

def genetic_algorithm(pop_size, num_gens):
    """ Voert de evolutie van Picobot uit voor het opgegeven aantal generaties
    met pop_size aantal programma's """

    programs = create_population(pop_size) # is een list
    print("Fitness wordt gemeten met ", NUM_TRIALS, "tests van ", NUM_STEPS, "stappen per test")
    best_programs = {}

    # Hoofdloop
    for gen in range(num_gens):
        print(f"Generatie {gen}")
        fitness_program_dict = {}
        fitnesses = []
        for program in programs:
            fitness = evaluate_fitness(program, NUM_TRIALS, NUM_STEPS)
            fitness_program_dict[fitness] = program
            fitnesses.append(fitness)
        
        sorted_fitnesses = sorted(fitnesses)
        sorted_programs = []
        for fitness in sorted_fitnesses:
            sorted_programs.append((fitness,fitness_program_dict[fitness]))     # Van laag naar hoog!
    
        average_fitness = (sum(fitnesses))/pop_size
        highest_fitness = sorted_programs[-1][0]        # Laatste in de lijst
        print("Gemiddelde fitness: ", average_fitness)
        print("Hoogste fitness: ", highest_fitness)
    
        # Sla het beste programma op in dictionary van beste programma's.
        # De f-string geeft het de naam best_p_gen1.txt, best_p_gen2.txt etc.
        best_programs[f"best_p_gen{gen}.txt"] = sorted_programs[-1][1]
        
        # Voer de volgende stappen (mutaties, paren) alleen uit t/m een-na-laatste generatie
        
        if gen < num_gens-1:
            # Creëer list met ouders
            cutoff = int(pop_size/10)
            parents = []
            for r in range(1,cutoff+1):
                parents.append(sorted_programs[-r][1])   # selecteert 10% programma's met de hoogste fitness en voegt ALLEEN PROGRAMMA toe
                
            # Ouders laten paren en voeg kinderen toe, samen met ouders, aan nieuwe generatie
            programs = parents      # Vervangt hele list programs met overgebleven ouders
            children = []
            for r in range(int(0.9*pop_size)):
                # Kies 2 ouders random
                parent1 = rn.choice(parents)
                parent2 = rn.choice(parents)
                while parent2 == parent1:
                    parent2 = rn.choice(parents)
                # Gebruik methode crossover op parent1 om met parent2 te paren
                child = parent1.crossover(parent2)
                children.append(child)
            
            # Voeg kinderen toe aan nieuwe generatie
            programs += children
            # print("Het aantal programma's in de nieuwe generatie is ", len(programs))

            # Kies mut (onbekend) random getallen voor programma's om te muteren
                # Kan ook met regel dat num uniek moet zijn (max. 1 mutatie per programma)
            mut = int(pop_size/MUTATE)
            to_mutate = []
            while len(to_mutate) < mut:
                num = rn.choice(range(pop_size))
                # if num not in to_mutate:
                to_mutate.append(num)
            for num in to_mutate:
                programs[num].mutate()

        # Bij de laatste generatie, print beste programma        
        else:
            print(sorted_programs[-1][1])

    for best_p in best_programs:
        save_to_file(best_p, best_programs[best_p])
    

genetic_algorithm(POPUL_SIZE, NUM_GENERATIONS)

# Mutaties: relatief vaak en zonder 1 mutatie/programma-contstraint lijkt beter

