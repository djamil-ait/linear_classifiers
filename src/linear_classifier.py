import numpy as np

class LinearClassifier:
    
    def __init__(self):
        #Initialization of the Weights
        self.Weight = np.zeros((10, 3072))
        self.Bias = np.zeros((10, 1)) 
        pass

    def hinge_loss(self, scores, Y):
        loss = 0.0
        for i in range(Y.shape[0]):
            loss  += max(0, 1 - Y[i] * scores[i])
        return loss

    def vectorized_hinge_loss(self, scores, Y):
        margins = 1 - Y * scores
        loss = np.maximum(0,margins)
        return np.sum(loss)

    def L2_regularization(M):
        reg = 0
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                reg += M[i,j]**2
        return reg

 
    def forward_pass(self, X, Y, lambda):
        Score = np.dot(self.Weight,X)
        loss = vectorized_hinge_loss(scores, Y) + lambda * L2_regularization(self.Weight)
        

    def backward_pass(self,X):
        Score = forward_pass(X)


    def train(self,X,Y):


    def predict(self;X):

    
        