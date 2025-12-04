##Document 3: Pythagorean Expectation w NFL 1958

#Defining variables for calculations 
team <- c("Baltimore Colts", "Chicago Bears", "Detroit Lions",
          "Green Bay Packers", "Los Angeles Rams", 
          "San Francisco Fourty-Niners", "Chicago Cardinals", 
          "Cleveland Browns", "New York Giants", "Philadelphia Eagles",
          "Pittsburgh Steelers", "Washington Redskins")

abbr <- c("BAL", "CHB", "DET", "GB", "LAR", "SF", "CHC", "CLE", "NYG", "PHI",
          "PIT", "WSH")

pointsAgainst <- c(203, 230, 276, 382, 278, 324, 356, 217, 183, 306, 230, 268)

pointsFor <- c(381, 298, 261, 193, 344, 257, 261, 302, 246, 235, 261, 214)

realWins <- c(9, 8, 4, 1, 8, 6, 2, 9, 9, 2, 7, 4)

seqTeams <- seq(1:32)

#Using defined variables to create new data
PyWins <- c((pointsFor^2.37)/(pointsFor^2.37 + pointsAgainst^2.37)*16)

diff <- c(realWins - PyWins)

NFLDiff <- data.frame(team, diff)

#Plotting the difference between the real wins and Pythagorean wins. 
windowsFonts(A = ("Times New Roman"))
plot(diff, pch = 20, col = "red", main = "Residual Plot on Accuracy of
     Pythagorean Wins in 2019", xlab = "Index(refer to NFLTotal Dataframe)",
     ylab = "Residual Difference", family = "A")

abline(h = 0, lty = 2, col = "blue")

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

#'The new Pythagorean Expectation doesn't work with the used formula because of 
#'a few reasons. Firstly, the amount of games isn't 16, it's either 11 or 12 
#'(dependent on the team). In addition, the equation may not adhere to the 
#'offense and defense importance in the game back in the past. 

PyWinsmult11 <- c((pointsFor^2.37)/(pointsFor^2.37 + pointsAgainst^2.37)*11)
diffmult11 <- c(realWins - PyWinsmult11)

plot(diffmult11, pch = 20, col = "red", main = "Residual Plot on Accuracy of 
     Adjusted Pythagorean Wins", xlab = "Index(refer to NFLTotalMult11 
     Dataframe", ylab = "Residual Difference", family = "A")

abline(h = 0, lty = 2, col = "blue")

#Testing the accuracy of multiplying by 11
diffAbsmult11 <- abs(diffmult11)
mean(diffAbsmult11)
median(diffAbsmult11)
mean(range(diffAbsmult11))

accmult11 <- c((mean(diffAbsmult11) + median(diffAbsmult11) + 
                     mean(range(diffAbsmult11)))/3)

rangeaccmult11 <- accmult11 * 2
cat(accmult11)
cat(rangeaccmult11)

NFLTotalMult11 <- data.frame(team, abbr, pointsFor, pointsAgainst, realWins,
                             PyWinsmult11, diffmult11)

#Let's try multiplying by 12.

PyWinsmult12 <- c((pointsFor^2.37)/(pointsFor^2.37 + pointsAgainst^2.37)*12)
diffmult12 <- c(realWins - PyWinsmult12)

plot(diffmult12, pch = 20, col = "red", main = "Residual Plot on Accuracy of 
     Adjusted Pythagorean Wins", xlab = "Index(refer to NFLTotalMult12 
     Dataframe", ylab = "Residual Difference", family = "A")

abline(h = 0, lty = 2, col = "blue")

#Testing the accuracy of multiplying by 12
diffAbsmult12 <- abs(diffmult12)
mean(diffAbsmult12)
median(diffAbsmult12)
mean(range(diffAbsmult12))

accuracymult12 <- c((mean(diffAbsmult12) + median(diffAbsmult12) + 
                     mean(range(diffAbsmult12)))/3)

rangeaccmult12 <- accuracymult12 * 2 
cat(accuracymult12)
cat(rangeaccmult12)

