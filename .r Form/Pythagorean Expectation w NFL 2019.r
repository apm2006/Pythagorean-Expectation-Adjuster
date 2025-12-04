##Document 2: Pythagorean Expectation w NFL 2019

#Defining variables for calculations 
team <- c("Arizona Cardinals", "Atlanta Falcons", "Carolina Panthers", 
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
          "Pittsburgh Steelers", "Tennessee Titans")

abbr <- c("ARI", "ATL", "CAR", "CHI", "DAL", "DET", "GB", "LAR", "MIN", "NO", 
          "NYG", "PHI", "SF", "SEA", "TB", "WSH", "BAL", "BUF", "CIN", "CLE",
          "DEN", "HOU", "IND", "JAX", "KC", "OAK", "LAC", "MIA", "NE", "NYJ",
          "PIT", "TEN")

realWins <- c(5, 7, 5, 8, 8, 3, 13, 9, 10, 13, 4, 9, 13, 11, 7, 3, 14, 10, 2, 6,
              7, 10, 7, 6, 12, 7, 5, 5, 12, 7, 8, 9)

pointsFor <- c(361, 381, 340, 280, 434, 341, 376, 394, 407, 458, 341, 385, 479, 
               405, 458, 266, 531, 314, 279, 335, 282, 378, 361, 300, 451, 313, 
               337, 306, 420, 276, 289, 402)

pointsAgainst <- c(442, 399, 470, 298, 321, 423, 313, 364, 303, 341, 451, 354,
                   310, 398, 449, 435, 282, 259, 420, 393, 316, 385, 373, 397, 
                   308, 419, 345, 494, 225, 359, 303, 331)

seqTeams <- seq(1:32)

#Using defined variables to create new data
PyWins <- c((pointsFor^2.37)/(pointsFor^2.37 + pointsAgainst^2.37)*16)

diff <- c(realWins - PyWins)

NFLDiff <- data.frame(team, diff)

#Plotting the difference between the real wins and Pythagorean wins. 
windowsFonts(A = windowsFont("Times New Roman"))
plot(diff, pch = 20, col = "red", main = "Residual Plot on Accuracy of 
     Pythagorean Wins in 2019", ylab = "Residual Difference", xlab = "Index
     (refer to NFLTotal Dataframe)", family = "A")

abline(h = 0, lty = 2, col = "blue")

#The bar plot helps mark the distance between the residual midline and the point.
barplot(diff, width = 1, cex.names = 0.35, cex.axis = 0.5, names.arg = seqTeams,
        main = "Barplot on the Accuracy of Predictions", col = "red", 
        family = "A")

#Other info to help understanding
NFLTotal <- data.frame(team, abbr, pointsFor, pointsAgainst, realWins, PyWins, 
                       diff)

diffAbs <- abs(diff)
mean(diffAbs)
median(diffAbs)
mean(range(diffAbs))

accuracyNFL <- c((mean(diffAbs) + median(diffAbs) + mean(range(diffAbs)))/3)
rangeaccNFL <- accuracyNFL * 2 
cat(accuracyNFL)
cat(rangeaccNFL)

