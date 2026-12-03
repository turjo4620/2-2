# 1. base_signal() -> builds the original signal x(t)
# 2. transform_signal() -> builds y(t) = alpha * x(-t)
# 3. main() -> creates the time axis, then loops: ask -> compute -> plot

# Import all libraries
import numpy as np
import matplotlib.pyplot as plt


def base_signal(t):
    x = np.exp(-t) * np.cos(t)
    x[(t < -np.pi) | (t > np.pi)] = 0 # x[mask] = 0 -> t should be between -pi and +pi
    return x


def transform_signal(t, x, alpha):
    # slicing -> x[start : stop : step]
    # step -> -1 walk backwards
    x_reversed = x[::-1]
    y = alpha * x_reversed
    return y


def main():
    t = np.linspace(-np.pi, np.pi, 1000)
    x = base_signal(t)

    while True:
        user_input = input("Enter alpha or 'q' to quit: ").strip()

        if user_input.lower() == 'q':
            print("Exiting program.")
            break                      

        try:
            alpha = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a number or 'q'.")
            continue                  

        y = transform_signal(t, x, alpha)

        # Creates a fresh blank figure, 8 inches wide and 5 inches tall. A new figure per iteration stops plots from piling on top of the previous one.         
        plt.figure(figsize=(8, 5))

        # t -> horizontal axis, x -> vertical axis | label is the name that the legend will show.
        plt.plot(t, x, label='x(t)')

        # same, just in the vertical axis
        plt.plot(t, y, label=f'y(t) = {alpha} * x(-t)')
        # f'y(t) = {alpha} * x(-t)' -> f-string

        plt.xlabel('t')
        plt.ylabel('Amplitude')
        plt.title('Time Reversal and Amplitude Scaling of x(t)')

        # Displays the legend box. Labels given in   plot stay invisible until calling this.
        plt.legend()


        # show grid
        plt.grid(True)

        # opens the window and pauses until closing
        plt.show()


# staring the program -> main starts

if __name__ == "__main__":
    main()