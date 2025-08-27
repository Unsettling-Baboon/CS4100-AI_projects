import util
import numpy as np
import matplotlib.pyplot as plt

np.seterr(all='raise')

factor = 2.0

class LinearModel(object):
    """Base class for linear models."""

    def __init__(self, theta = None):
        """
        Args:
            theta: Weights vector for the model.
        """
        self.theta = theta

    def fit(self, X, y):
        """Run solver to fit linear model. You have to update the value of
        self.theta using the normal equations.

        Args:
            X: Training example inputs. Shape (n_examples, dim).
            y: Training example labels. Shape (n_examples,).
        """
        # *** START CODE HERE ***

        # calculate the matrices relevant to the normal equation
        X_T_X = np.dot(X.T, X)
        X_y = np.dot(X.T, y)

        # plug into the normal equation
        self.theta = np.linalg.solve(X_T_X, X_y)

        # *** END CODE HERE ***

    def create_poly(self, k, X):
        """
        Generates a polynomial feature map using the data x.
        The polynomial map should have powers from 0 to k
        Output should be a numpy array whose shape is (n_examples, k+1)

        Args:
            X: Training example inputs. Shape (n_examples, 2).
        """
        # *** START CODE HERE ***
            
        # define the output matrix with correct shape
        output = np.empty((X.shape[0], k + 1))
        
        # find the feature to transmit across the columns
        feature_to_transform = X[:, 1]
            
        # iterate over the matrix and fill it
        for i in range(0, k + 1):
            output[:, i] = np.power(feature_to_transform, i).flatten()

        # return the result
        return output
    
        # *** END CODE HERE ***


    def predict(self, X):
        """
        Make a prediction given new inputs x.
        Returns the numpy array of the predictions.

        Args:
            X: Inputs of shape (n_examples, dim).

        Returns:
            Outputs of shape (n_examples,).
        """
        # *** START CODE HERE ***

        # create the prediction array
        prediction = np.dot(X, self.theta)

        # return the prediction array
        return prediction
        
        # *** END CODE HERE ***

def run_exp(train_path, ks=[1, 2, 3, 5, 10, 20], filename='plot.png'):
    model = LinearModel()
    train_x, train_y = util.load_dataset(train_path, add_intercept = True)
    plot_x = np.ones([70, 2])
    plot_x[:, 1] = np.linspace(-factor*np.pi, factor*np.pi, 70)
    plt.figure()
    plt.scatter(train_x[:, 1], train_y)

    for k in ks:
        '''
        Our objective is to train models and perform predictions on plot_x data
        '''
        # *** START CODE HERE ***

        X = np.column_stack((np.ones(train_x.shape[0]), train_x[:, 1]))
        X_poly = model.create_poly(k, X)
        model.fit(X_poly, train_y)
        plot_y = model.predict(X_poly)

        # *** END CODE HERE ***
        '''
        Here plot_y are the predictions of the linear model on the plot_x data
        '''
        plt.ylim(-2, 2)
        plt.plot(plot_x[:, 1], plot_y, label='k=%d' % k)

    plt.legend()
    plt.savefig(filename)
    plt.clf()


def main(train_path, small_path):
    '''
    Run all expetriments
    '''
    # *** START CODE HERE ***

    run_exp(train_path)

    # *** END CODE HERE ***

if __name__ == '__main__':
    main(train_path='train.csv',
        small_path='small.csv')
