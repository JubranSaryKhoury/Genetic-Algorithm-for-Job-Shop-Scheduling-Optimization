# AI Project
# Jubran Khoury 1201264
# Yazan Fares 1210012

from Gene import Gene
import csv
import random
from time import sleep

Machines = []
Chromosomes = []
numOfMachines = 0
numOfJobs = 0
numOfGenes = 0
Population_count = 10  # The number of Chromosomes to be generated and make the population
NumOfGenerations = 5
# Read the Jobs file (.CSV)
Jobs = []
with open('Jobs1.csv', newline='') as csvfile:
    reader = csv.reader(csvfile)
    header = next(reader)
    numOfMachines = len(header) - 1
    machine_names = header[1:]
    numOfJobs = sum(1 for _ in reader)  # Calculate the number of jobs
    csvfile.seek(0)
    next(reader)

    for row in reader:
        job = row.pop(0)
        Jobs.append({"Job": job, "Values": [int(value) for value in row]})

# Read the JobsOrder file (.txt)
Order = []
with open('JobsOrder.txt', 'r') as txtfile:
    for line in txtfile:
        fields = line.strip().split('\t')
        job = fields.pop(0)
        try:
            Order.append({"Job": job, "Values": [val for val in fields]})
        except ValueError as e:
            print(f"Error occurred!")
            continue

Population = []  # Population is a list of chromosomes

for _ in range(Population_count):
    chromosome = []  # Chromosome is a list of genes

    random_job = random.sample(range(1, numOfJobs + 1), numOfJobs)

    # Iterate through each phase of all jobs
    for phase_index in range(numOfMachines):
        for job_number in random_job:
            phase = f"Phase_{phase_index + 1}"
            machine = phase_index + 1
            time = Jobs[job_number - 1]["Values"][phase_index]
            gene = Gene(job_number, phase, machine, time)
            chromosome.append(gene)

    Population.append(chromosome)

# Print the population
print("Population:")
for i, chromosome in enumerate(Population):
    print(f"Chromosome {i + 1}:")
    for gene in chromosome:
        print(vars(gene))
    print()


# The fitness function (depend on less waiting time)
def fitness_function(chromosome):
    # Total waiting time for each chromosome => sum of all waiting times of its genes (phases)
    # Initially the waiting time for each gene(phase) is 0
    waiting_times = [0] * len(chromosome)
    total_waiting_time = 0

    for i, gene in enumerate(chromosome):
        arrival_time = 0  # Arrival time for all phases is zero
        current_machine = gene.Machine
        time_entered_machine = max(arrival_time, waiting_times[current_machine - 1])
        waiting_time = time_entered_machine - arrival_time
        total_waiting_time += waiting_time

        waiting_times[current_machine - 1] = time_entered_machine + gene.Time

    return total_waiting_time


def Mutation(child):
    randChild = random.randint(0, len(child) - 1)
    """ print(randChild)
    print(vars(child[randChild])) """
    for i in range(len(child) - 1):
        if (child[randChild][0] == child[i][0]):
            continue
        elif (child[randChild][1] == child[i][1]):
            temp = child[randChild]
            child[randChild] = child[i]
            child[i] = temp
            flag = True
            break
    print("new mutated child")

    for a in child:
        print(vars(a))
    print(fitness_function(child))
    return child


def DetectRepetitions(child1, child2):
    for gene in range(len(child1) - 1):
        for i in range(gene + 1, len(child1)):
            if (gene == i):
                continue
            elif (vars(child1[gene]) == vars(child1[i])):
                """ print("child1")
                print(vars(child1[gene]))
                print(vars(child1[i])) """
                child1_repeated = gene
                flag1 = True
                break
            else:
                flag1 = False
        if (flag1 == True):
            break
    for gene in range(len(child2) - 1):
        for i in range(gene + 1, len(child2)):
            if (gene == i):
                continue
            elif (vars(child2[gene]) == vars(child2[i])):
                """ print("child2")
                print(vars(child2[gene]))
                print(vars(child2[i])) """
                child2_repeated = gene
                flag2 = True
                break
            else:
                flag2 = False
        if (flag2 == True):
            break
    if (flag1 == True and flag2 == True):
        temp = child1[child1_repeated]
        child1[child1_repeated] = child2[child2_repeated]
        child2[child2_repeated] = temp
    return child1, child2


def CompareChildrenWithParents(parent1, parent2, child1, child2):
    if (fitness_function(parent1) > fitness_function(parent2)):
        if (fitness_function(child1) < fitness_function(parent1)):
            parent1 = child1
            print("parent1 swapped with child1")
        elif (fitness_function(child2) < fitness_function(parent1)):
            parent1 = child2
            print("parent1 swapped with child2")
        elif (fitness_function(child1) < fitness_function(parent2)):
            parent2 = child1
            print("parent2 swapped with child1")
        elif (fitness_function(child2) < fitness_function(parent2)):
            parent2 = child2
            print("parent2 swapped with child2")
    elif (fitness_function(parent2) > fitness_function(parent1)):
        if (fitness_function(child1) < fitness_function(parent2)):
            parent2 = child1
            print("parent2 swapped with child1")
        elif (fitness_function(child2) < fitness_function(parent2)):
            parent2 = child2
            print("parent2 swapped with child2")
        elif (fitness_function(child1) < fitness_function(parent1)):
            parent1 = child1
            print("parent1 swapped with child1")

        elif (fitness_function(child2) < fitness_function(parent1)):
            parent1 = child2
            print("parent1 swapped with child2")
    else:
        if (fitness_function(child1) < fitness_function(parent1)):
            parent1 = child1
            print("parent1 swapped with child1")
        elif (fitness_function(child1) < fitness_function(parent2)):
            parent2 = child1
            print("parent2 swapped with child1")
        elif (fitness_function(child2) < fitness_function(parent1)):
            parent1 = child2
            print("parent1 swapped with child2")
        elif (fitness_function(child2) < fitness_function(parent2)):
            parent2 = child2
            print("parent2 swapped with child2")
    return parent1, parent2


def CrossOver(parent1, parent2):
    # Generate a random index for crossover point
    crossover_point = random.randint(0, numOfGenes - 1)

    # Create children chromosomes from parents
    child1 = parent1[:crossover_point] + parent2[
                                         crossover_point:]  # from the begining(index 0) to crossover_point + from crossover_point to the last index
    child2 = parent2[:crossover_point] + parent1[crossover_point:]

    return child1, child2


# Apply the fitness function for each chromosome in the population
fitness_scores = [(i, fitness_function(chromosome)) for i, chromosome in enumerate(Population)]

# Sort chromosomes based on fitness
sorted_fitness_scores = sorted(fitness_scores, key=lambda x: x[1])

# Select the two chromosomes with the best fitness function as parents (less waiting time => best fitness function)
parent1_chromosome = sorted_fitness_scores[0][0]
parent2_chromosome = sorted_fitness_scores[1][0]

parent1 = Population[parent1_chromosome]
parent2 = Population[parent2_chromosome]

print("--------------------------------------------------------------------")

for i in range(NumOfGenerations):

    mutation = random.random()
    print(f"Generation {i + 1}")
    print("=====================================================================")
    print("Parent 1:")
    for gene in parent1:
        numOfGenes = numOfGenes + 1
        print(vars(gene))
    print(fitness_function(parent1))
    print("\nParent 2:")
    for gene in parent2:
        print(vars(gene))
    print(fitness_function(parent2))

    print("--------------------------------------------------------------------")

    child1, child2 = CrossOver(parent1, parent2)
    child1, child2 = DetectRepetitions(child1, child2)

    print("\nChild 1:")
    for gene in child1:
        print(vars(gene))
    print(fitness_function(child1))
    print("\nChild 2:")
    for gene in child2:
        print(vars(gene))
    print(fitness_function(child2))
    print("--------------------------------------------------------------------")
    if (mutation > 0.8):
        randChild = random.random()
        if (randChild < 0.5):
            print("Child 1 mutated")
            child1 = Mutation(child1)
        else:
            print("Child 2 mutated")
            child2 = Mutation(child2)
    parent1, parent2 = CompareChildrenWithParents(parent1, parent2, child1, child2)
print("Good enough child 1:")
for gene in parent1:
    numOfGenes = numOfGenes + 1
    print(vars(gene))
print(fitness_function(parent1))
print("Good enough child 2:")
for gene in parent2:
    print(vars(gene))
print(fitness_function(parent2))

""" print("--------------------------------------------------------------------")
# Print waiting time for each chromosome
for i, chromosome in enumerate(Population):
    total_waiting_time = fitness_function(chromosome)
    print(f"Total Waiting Time for Chromosome {i + 1} = {total_waiting_time}")
    print() """