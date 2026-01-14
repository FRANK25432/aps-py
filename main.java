import java.util.Scanner;

public class ATM {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        double balance = 1000.00;
        String envPin = System.getenv("ATM_PIN");
        final String PIN = (envPin != null && !envPin.isEmpty()) ? envPin : "1234";
        if (envPin != null && !envPin.isEmpty()) {
            System.out.println("PIN loaded from environment (ATM_PIN).");
        } else {
            System.out.println("Using default PIN. Set ATM_PIN environment variable to change it.");
        }
        int attempts = 0;
        boolean authenticated = false;

        // PIN authentication with up to 3 attempts
        while (attempts < 3 && !authenticated) {
            System.out.print("Enter your 4-digit PIN: ");
            String entered = input.nextLine().trim();
            if (entered.equals(PIN)) {
                authenticated = true;
            } else {
                attempts++;
                int left = 3 - attempts;
                if (left > 0) {
                    System.out.println("Incorrect PIN. Attempts left: " + left);
                }
            }
        }

        if (!authenticated) {
            System.out.println("Too many failed attempts. Your card is blocked.");
            input.close();
            return;
        }

        int choice = 0;
        do {
            System.out.println("\n--- ATM Menu ---");
            System.out.println("1. Check Balance");
            System.out.println("2. Deposit money");
            System.out.println("3. Withdraw money");
            System.out.println("4. Exit");
            System.out.print("Choose an option: ");

            if (!input.hasNextInt()) {
                System.out.println("Invalid choice. Please enter a number.");
                input.nextLine();
                continue;
            }

            choice = input.nextInt();

            switch (choice) {
                case 1:
                    System.out.printf("Your current balance: $%.2f%n", balance);
                    break;
                case 2:
                    System.out.print("Enter amount to deposit: ");
                    if (!input.hasNextDouble()) {
                        System.out.println("Invalid amount.");
                        input.nextLine();
                        break;
                    }
                    double deposit = input.nextDouble();
                    if (deposit > 0) {
                        balance += deposit;
                        System.out.printf("Successfully deposited $%.2f. New balance: $%.2f%n", deposit, balance);
                    } else {
                        System.out.println("Invalid amount. Deposit must be positive.");
                    }
                    break;
                case 3:
                    System.out.print("Enter amount to withdraw: ");
                    if (!input.hasNextDouble()) {
                        System.out.println("Invalid amount.");
                        input.nextLine();
                        break;
                    }
                    double withdraw = input.nextDouble();
                    if (withdraw > 0 && withdraw <= balance) {
                        balance -= withdraw;
                        System.out.printf("Please take your cash: $%.2f. New balance: $%.2f%n", withdraw, balance);
                    } else if (withdraw > balance) {
                        System.out.println("Insufficient balance.");
                    } else {
                        System.out.println("Invalid amount.");
                    }
                    break;
                case 4:
                    System.out.println("Thank you for using the ATM. Goodbye!");
                    break;
                default:
                    System.out.println("Invalid choice! Try again!");
            }
            // consume end-of-line after numeric input to prepare for next readline()
            input.nextLine();
        } while (choice != 4);

        input.close();
    }
}