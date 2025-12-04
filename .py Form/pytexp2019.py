##Document 2: Pythagorean Expectation w NFL 2019 (Python Variation)

#*** IMPORTANT ***
'''
    #*Modules Needed
        - Pandas (used to create a dataframe)
        - Matplotlib (used to create plots)

    #*Recommended Extensions (for VSCode users):
        - Better Comments (makes comments with "*" highlighted)
        - Bracket Pair Colorizer 2 (differentiates bracket pairings with different colors)
'''

#*Defining variables for calculations 
team = ["Arizona Cardinals", "Atlanta Falcons", "Carolina Panthers", 
        "Chicago Bears", "Dallas Cowboys", "Detroit Lions", 
        "Green Bay Packers", "Los Angeles Rams", "Minnesota Vikings", 
        "New Orleans Saints", "New York Giants", "Philadephia Eagles", 
        "San Francisco Fourty-Niners", "Seattle Seahawks", 
        "Tampa Bay Buccaneers", "Washington Redskins", 
        "Baltimore Ravens", "Buffalo Bills", "Cincinnati Bengals", 
        "Cleveland Browns", "Denver Broncos", "Houston Texans", 
        "Indianapolis Colts", "Jacksonville Jaguars", "Kansas City Chiefs", 
        "Oakland Raiders", "Los Angeles Chargers", 
        "Miami Dolphins", "New England Patriots", "New York Jets", 
        "Pittsburgh Steelers", "Tennessee Titans"]

abbr = ["ARI", "ATL", "CAR", "CHI", "DAL", "DET", "GB", "LAR", "MIN", "NO", 
         "NYG", "PHI", "SF", "SEA", "TB", "WSH", "BAL", "BUF", "CIN", "CLE",
         "DEN", "HOU", "IND", "JAX", "KC", "OAK", "LAC", "MIA", "NE", "NYJ",
         "PIT", "TEN"]

realWins = [5, 7, 5, 8, 8, 3, 13, 9, 10, 13, 4, 9, 13, 11, 7, 3, 14, 10, 2, 6,
             7, 10, 7, 6, 12, 7, 5, 5, 12, 7, 8, 9]

pointsFor = [361, 381, 340, 280, 434, 341, 376, 394, 407, 458, 341, 385, 479, 
             405, 458, 266, 531, 314, 279, 335, 282, 378, 361, 300, 451, 313, 
             337, 306, 420, 276, 289, 402]

pointsAgainst = [442, 399, 470, 298, 321, 423, 313, 364, 303, 341, 451, 354,
                 310, 398, 449, 435, 282, 259, 420, 393, 316, 385, 373, 397, 
                 308, 419, 345, 494, 225, 359, 303, 331]

seqTeams = list(range(1, 33))

#*Using defined variables to create data 

expFor = []
expAgainst = []
expDeno = []
PyWins = []

for i in range(32):
    expFor.append(pointsFor[i] ** 2.37)

for i in range(32):
    expAgainst.append(pointsAgainst[i] ** 2.37)

for i in range(32):
    expDeno.append(expFor[i] + expAgainst[i])

for i in range(32): 
    PyWins.append(expFor[i] / expDeno[i] * 16)

print(PyWins)

diff = []

for i in range(32):
    diff.append(realWins[i] - PyWins[i])

#*Create a dataframe with all the calculated variables
import pandas as pd 

data2019 = {
    "Index" : seqTeams,
    "Team" : team,
    "Abbreviation" : abbr,
    "Points For" : pointsFor,
    "Points Against" : pointsAgainst,
    "Real Wins" : realWins,
    "Pythagorean Wins" : PyWins,
    "Difference" : diff
}

NFLTotal = pd.DataFrame(data2019)
print(NFLTotal)

#*Plotting the difference between the real wins and Pythagorean wins 
import matplotlib.pyplot as plt 

plt.rcParams["font.family"] = "Times New Roman"
plt.scatter(seqTeams, diff, color = "r")
plt.title("Residual Plot on Accuracy of Pythagorean Expectation 2020")
plt.xlabel("Index(refer to NFLTotal Dataframe)")
plt.ylabel("Residual Difference")

plt.axhline(y = 0, color = "b", linestyle = "dashed")
plt.show()

