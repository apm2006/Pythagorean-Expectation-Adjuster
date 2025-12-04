##Document 3: Pythagorean Expectation w NFL 1958 (Python Variation)

#*** IMPORTANT ***
'''
    #*Modules Needed
        - Pandas (used to create a dataframe)
        - Matplotlib (used to create plots)
        - Statistics (used to compute estimators)

    #*Recommended Extensions (for VSCode users):
        - Better Comments (makes comments with "*" highlighted)
        - Bracket Pair Colorizer 2 (differentiates bracket pairings with different colors)
'''

#*Defining variables for calculations 
team = ["Baltimore Colts", "Chicago Bears", "Detroit Lions",
        "Green Bay Packers", "Los Angeles Rams", 
        "San Francisco Fourty-Niners", "Chicago Cardinals", 
        "Cleveland Browns", "New York Giants", "Philadelphia Eagles",
        "Pittsburgh Steelers", "Washington Redskins"]

abbr = ["BAL", "CHB", "DET", "GB", "LAR", "SF", "CHC", "CLE", "NYG", "PHI",
        "PIT", "WSH"]

pointsAgainst = [203, 230, 276, 382, 278, 324, 356, 217, 183, 306, 230, 268]

pointsFor = [381, 298, 261, 193, 344, 257, 261, 302, 246, 235, 261, 214]

realWins = [9, 8, 4, 1, 8, 6, 2, 9, 9, 2, 7, 4]

seqTeams = list(range(1, 13))

#*Using defined variables to create data 
expFor = []
expAgainst = []
expDeno = []
PyWins = []

for i in range(len(seqTeams)):
    expFor.append(pointsFor[i] ** 2.37) #len(seqTeams) is just the length of the indexing which is the number of datapoints

for i in range(len(seqTeams)):
    expAgainst.append(pointsAgainst[i] ** 2.37)

for i in range(len(seqTeams)):
    expDeno.append(expFor[i] + expAgainst[i])

for i in range(len(seqTeams)):
    PyWins.append(expFor[i] / expDeno[i] * 16)

print(PyWins)
diff = []

for i in range(len(seqTeams)):
    diff.append(realWins[i] - PyWins[i])

print(diff)

#*Create a dataframe with all the calculated variables 
import pandas as pd 

data1958 = {
    "Index" : seqTeams,
    "Team" : team,
    "Abbreviations" : abbr,
    "Points For" : pointsFor,
    "Points Against" : pointsAgainst,
    "Real Wins" : realWins,
    "Pythagorean Wins" : PyWins,
    "Difference" : diff
}

NFLTotal = pd.DataFrame(data1958)
print(NFLTotal)

#*Plotting the difference between the real wins and Pythagorean wins 
import matplotlib.pyplot as plt 

plt.rcParams["font.family"] = "Times New Roman"
plt.scatter(seqTeams, diff, color = "r")
plt.title("Residual Plot on Accuracy of Pythagorean Expectation 1958")
plt.xlabel("Index(refer to NFLTotal Dataframe)")
plt.ylabel("Residual Difference")

plt.axhline(y = 0, color = "b", linestyle = "dashed")
plt.show()

'''
The new Pythagorean Expectation doesn't work with the used formula because of 
a few reasons. Firstly, the amount of games isn't 16, it's either 11 or 12 
(dependent on the team). In addition, the equation may not adhere to the 
offense and defense importance in the game back in the past. 
'''

PyWinsmult11 = []

for i in range(len(seqTeams)):
    PyWinsmult11.append(expFor[i] / expDeno[i] * 11)

print(PyWinsmult11)

diffmult11 = []

for i in range(len(seqTeams)):
    diffmult11.append(realWins[i] - PyWinsmult11[i])

plt.scatter(seqTeams, diffmult11, color = "r")
plt.title("Residual Plot on Accuracy of Adjusted Pythagorean Expectation 1958")
plt.xlabel("Index(refer to NFLTotal Dataframe)")
plt.ylabel("Residual Difference")

plt.axhline(y = 0, color = "b", linestyle = "dashed")
plt.show()

#*Testing the accuracy of multiplying by 11
import statistics 

diffAbsmult11 = [abs(i) for i in diffmult11]
mean = sum(diffAbsmult11) / len(diffAbsmult11)
median = statistics.median(diffAbsmult11)
midrange = (min(diffAbsmult11) + max(diffAbsmult11)) / 2
estimatorlist = [mean, median, midrange]

accuracy = sum(estimatorlist) / len(estimatorlist)
print(accuracy) #On average, there is a deviation of around 1 win with the adjusted 11 win Pythagorean expectation.

