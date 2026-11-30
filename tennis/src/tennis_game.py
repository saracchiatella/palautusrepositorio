LOVE = 0
FIFTEEN = 1
THIRTY = 2
FORTY = 3
class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1
    
    def equal_score(self):
        if self.player1_score == LOVE:
            score = "Love-All"
        elif self.player1_score == FIFTEEN:
            score = "Fifteen-All"
        elif self.player1_score == THIRTY:
            score = "Thirty-All"
        else:
            score = "Deuce"
        return score

    def winning_score(self):
        minus_result = self.player1_score - self.player2_score
        if minus_result == 1:
            score = "Advantage player1"
        elif minus_result == -1:
            score = "Advantage player2"
        elif minus_result >= 2:
            score = "Win for player1"
        else:
            score = "Win for player2"
        return score

    def get_score_name(self, player_score):

        if player_score == LOVE:
            return "Love"
        elif player_score == FIFTEEN:
            return "Fifteen"
        elif player_score == THIRTY:
            return "Thirty"
        elif player_score == FORTY:
            return "Forty"
    


    def get_score(self):

        if self.player1_score == self.player2_score:
             score = self.equal_score()
        elif self.player1_score >= 4 or self.player2_score >= 4:
            score = self.winning_score()
                
        else:
            score = self.get_score_name(self.player1_score) + "-"
            score += self.get_score_name(self.player2_score)
            
        return score
