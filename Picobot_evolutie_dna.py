# Met 4 ipv 5 toestanden:
# Er zijn 36 regels (dit kan niet meer of minder zijn) met voor elk 16 mogelijkheden (4 richtingen x 4 andere toestanden)
# Dus met 'genen' van 2 basen codeert een 'DNA'-strand voor elke mogelijkheid. Dan 72 basen nodig
  # Er is geen check voor geldige regel of niet, betekent dat er detrimental mutaties kunnen komen
# Elk gen codeert voor een reactie bij één omgeving + toestand, in de volgorde: 0 (alle omgevingen) t/m 3 (alle omgevingen)

import random as rn

# Definieer globale constanten (aantal vakjes, muren etc)

HEIGHT = 25
WIDTH = 25
NUM_STATES = 4 # 4 Voor combineren met genen
NUM_STEPS = 800
POPUL_SIZE = 200
NUM_GENERATIONS = 20
NUM_TRIALS = 40
MUTATE = 3          #aantal mutaties = 1/MUTATE van popul_size


# DICTIONARY met alle coderingen van 2-base genen voor regel Picobot in de vorm van tuple: (direction, newState)
geneToRule = {
    'AA': ('N',1),
    'AC': ('S',0),
    'AG': ('E',0),
    'AT': ('E',3),
    'CA': ('W',3),
    'CC': ('W',2),
    'CG': ('S',1),
    'CT': ('N',2),
    'GA': ('N',3),
    'GC': ('E',1),
    'GG': ('S',2),
    'GT': ('W',1),
    'TA': ('W',0),
    'TC': ('E',2),
    'TG': ('S',3),
    'TT': ('N',0)
}


class Program():
    
    def __init__(self):
        self.rules = {}
        self.genome = []
    
    # Verander dit naar representeren van het DNA en het fenotype?
    def __repr__(self):
        keys = list(self.rules.keys())
        # sorted_keys = sorted(keys) 
        print_string = f"Genotype:\n"
        for base in self.genome:
            print_string += base
        print_string += f"\n \nPhenotype:\n"
        for rule in keys:    
            add = f"{rule[0]} {rule[1]} -> {self.rules[rule][0]} {self.rules[rule][1]}\n"
            print_string += add
        return print_string    

    def randomGenome(self):
        """ Creëert een DNA-string van 72 basen (zodat 36 'genen' voor Picobot)"""
        for r in range(72):
            base = returnRandomBase()
            self.genome += [base]

    # OUDE FUNCTIE def randomize(self):
    #     """
    #     Creëert willekeurige regels voor Picobot als dicitonary van tuples
    #     in de vorm "{("state, surroundings"):("direction, new state")]}
    #     """
    #     # Welke omgevingen mogelijk:
    #     # xxxx
    #     # NxWx (hoek)
    #     # Nxxx (rand)
    #     # NExx (hoek)
    #     # xExx (rand)
    #     # xExS ...
    #     # xxxS
    #     # xxWS
    #     # xxWx
    #     surroundings = ["xxxx","NxWx","Nxxx","NExx","xExx","xExS","xxxS","xxWS","xxWx"]
        
    #     # Creëer random regel voor toestanden 0 t/m (num_states-1) en elk van 9 bovenstaande toestanden:
    #     for n in range(NUM_STATES):
    #         for s in surroundings:
    #             direction = rn.choice(["N","E","W","S"])
    #             while direction in s:
    #                 direction = rn.choice(["N","E","W","S"])
    #             new_state = rn.choice(range(NUM_STATES))
    #             self.rules[(n,s)] = (direction, new_state)  # Maakt nieuw element in dictionary self.rules
    
    def compareDNA(self,other):
        """ Vergelijkt het DNA van 2 Picobots en geeft het percentage gelijk DNA terug """
        
        commonBases = 0
        for r in range(72):
            if self.genome[r] == other.genome[r]:
                commonBases += 1
        percentage = (commonBases/72) * 100
        return f"{percentage} % common DNA"

    # Functie voor 'translatie' van een gen naar een Picobot-regel.
    # ALTIJD UITVOEREN na mutatie(s)
    def translate(self):
        """ Geeft een dictionary van regels door het aflezen van het genoom van de Picobot
        en de bijbehorende regel toe te voegen aan de dictionary """
        # Leeg de dictionary met regels zodat je, na mutatie, niet alleen maar regels erbij schrijft
        self.rules.clear()
        # Maak lijst met alle keys op volgorde van index 0 t/m 44. Volgorde: toestand 0 (alle omgevingen) -> toestand 1 "" etc.        
        surroundings = ["xxxx","NxWx","Nxxx","NExx","xExx","xExS","xxxS","xxWS","xxWx"]
        ruleKeys = []
        for i in range(NUM_STATES):
            for s in surroundings:
                ruleKeys.append((i,s))
        for r in range(36):
            # Selecteer eerstvolgende 2 baseparen van genome en begin steeds weer 2 verder! Dus r*2 en (r*2)+1
            gene = self.genome[2*r] + self.genome[2*r + 1]
            # print(gene)
            newRule = geneToRule[gene]
            # Maak nieuw entry in dictionary rules met de vorm {r: (direction, newState)}. r later veranderen naar tuple!
            # Geef voor key een combinatie van omgeving + toestand op basis van lijst
            self.rules[ruleKeys[r]] = newRule

    def get_move(self, state, surroundings):
        """
        Takes a state of Picobot as integer and its surroundings in "NEWS" form as a string
        and returns the corresponding next step as according to the dictionary of rules
        """
        return self.rules[(state, surroundings)]

    def mutate(self):
        """ Muteert een willekeurige base in DNA naar een willekeurige andere base """
        # Select base INDEX to mutate
        toMutate = rn.choice(range(len(self.genome)))
        # Select random base
        newBase = returnRandomBase()
        # Verander toMutate in newBase als ze verschillend zijn
        while self.genome[toMutate] == newBase:
            newBase = returnRandomBase()    
        self.genome[toMutate] = newBase

    # OUDE FUNCTIE def mutate(self):
    #     """ Muteert random een regel uit self.rules van een programma
    #      naar een geldige regel die anders is dan de oude regel """

    #     # Selecteer een random regel
    #     keys = list(self.rules.keys())
    #     rule = rn.choice(keys)

    #     # Zorg dat regel geldig is volgens regels van randomize
    #     direction = rn.choice(["N","E","W","S"])
    #     while direction in rule[1]:
    #         direction = rn.choice(["N","E","W","S"])
    #     new_state = rn.choice(range(NUM_STATES))

    #     # Zorg dat regel niet oude regel blijft
    #     while direction == self.rules[rule][0] and new_state == self.rules[rule][1]:
    #         direction = rn.choice(["N","E","W","S"])
    #         while direction in rule[1]:
    #             direction = rn.choice(["N","E","W","S"])
    #         new_state = rn.choice(range(NUM_STATES))
        
    #     self.rules[rule] = (direction, new_state)
    
    def crossover(self, other):
        # VERANDER Omdat 3 toestanden
        """ Neemt 2 programs en geeft 18 genen (36 basen) van de één en 18 van de ander
          aan een nieuw programma, child, en geeft vervolgens child terug """

        # Maak een nieuw object van Program aan en geef de helft van het genoom van de één en helft van de ander
        child = Program()
        # Randomize van welke ouder de eerste helft en van welke de andere helft
            # Klopt regel van 'alle regels per toestand van één ouder' nog? Volgens mij wel, want in Translate
            # coderen genen t/m gen 18 voor toestanden 0 en 1 en vanaf gen 19 voor toestanden 2 en 3
        child.genome += self.genome[:36]
        child.genome += other.genome[36:]

        # # Voeg regels van toestanden t/m cutoff van self toe aan child.rules
        # for rule in sorted_keys_self:
        #     if rule[0] <= cutoff:
        #         child.rules[(rule[0],rule[1])] = (self.rules[rule][0], self.rules[rule][1])
        # # Voeg regels van toestanden hoger dan cutoff toe aan child.rules
        # for rule in sorted_keys_other:
        #     if rule[0] > cutoff:
        #         child.rules[(rule[0],rule[1])] = (other.rules[rule][0], other.rules[rule][1])
    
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
            return 'Invalid movement'

        # Check of Picobot niet op de muur beweegt. Zo ja, laat run stoppen
        if self.room[self.prow][self.pcol] == 'W':
            return 'Invalid movement'
        # Als geldige beweging: Nieuwe locatie Picobot gemarkeerd als 'P' (zo niet meetellen als Picobot op een muur gaat)
        else:
            self.room[self.prow][self.pcol] = 'P'
        #Nieuwe toestand
        self.state = move[1]

    def run(self, steps):
        """ Laat Picobot het aantal stappen doen opgegeven met steps """
        for r in range(steps):
            if self.step() == 'Invalid movement':
                break

    def fraction_visited_cells(self):
        """ Berekent de fractie van cellen in room die Picobot bezocht heeft """
        visited = 0
        for row in range(HEIGHT):
            for col in range(WIDTH):
                if self.room[row][col] == 'o' or self.room[row][col] == 'P':
                    visited += 1
        
        return visited/((HEIGHT-2)*(WIDTH-2))

# Overige functies

def returnRandomBase():
    bases = ['A','C','G','T']
    return rn.choice(bases)


def create_population(POPUL_SIZE):
    """Creëert populatie van opgegeven aantal Picobots met willekeurig genoom en vertaalt deze naar regels"""
    programs = []
    for r in range(POPUL_SIZE):
        program_r = Program()
        program_r.randomGenome()
        program_r.translate()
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
        best_programs[f"DNA_best_p_gen{gen}.txt"] = sorted_programs[-1][1]
        
        # Voer de volgende stappen (mutaties, paren) alleen uit t/m een-na-laatste generatie
        
        if gen < num_gens-1: #VERANDER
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
            # Dit pas na mutaties en translatie ?
            programs += children
            print("Het aantal programma's in de nieuwe generatie is ", len(programs))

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
            for program in programs:
                program.translate()

        # Bij de laatste generatie, print beste programma        
        else:
            print(sorted_programs[-1][1])

    for best_p in best_programs:
        save_to_file(best_p, best_programs[best_p])
    

genetic_algorithm(POPUL_SIZE, NUM_GENERATIONS)

# Mutaties: Vergelijkbaar met picobot zonder DNA, of iets vaker, lijkt gunstig, maar fluctueert erg.
