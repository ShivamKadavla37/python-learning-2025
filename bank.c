#include <stdio.h>

struct BankAccount
{
    int accountnumber;
    float balance;
    float interest;
};

int main()
{
    struct BankAccount acc;
    struct BankAccount *ptr = &acc;

    int choice = 0;
    float amount;

    ptr->accountnumber = 0;
    ptr->balance = 0;
    ptr->interest = 0;

    while (choice != 6)
    {
        printf("\n============ Bank Menu ============\n");
        printf("1. Open Account\n");
        printf("2. Deposit Amount\n");
        printf("3. Withdraw Amount\n");
        printf("4. Calculate Interest\n");
        printf("5. Display Account Details\n");
        printf("6. Exit\n");

        printf("Enter Your Choice: ");
        scanf("%d", &choice);

        switch (choice)
        {
        case 1:
            printf("Enter Account Number: ");
            scanf("%d", &ptr->accountnumber);

            printf("Enter Initial Balance: ");
            scanf("%f", &ptr->balance);

            ptr->interest = 0;
            printf("Account Created Successfully!\n");
            break;

        case 2:
            printf("Enter Deposit Amount: ");
            scanf("%f", &amount);

            if (amount > 0)
            {
                ptr->balance += amount;
                printf("Deposit Successful!\n");
            }
            else
            {
                printf("Invalid Amount!\n");
            }
            break;

        case 3:
            printf("Enter Withdraw Amount: ");
            scanf("%f", &amount);

            if (amount > 0 && (ptr->balance - amount) >= 1000)
            {
                ptr->balance -= amount;
                printf("Withdrawal Successful!\n");
            }
            else
            {
                printf("Withdrawal Not Allowed!\n");
            }
            break;

        case 4:
            if (ptr->balance >= 50000)
                ptr->interest = ptr->balance * 0.06;
            else if (ptr->balance >= 20000)
                ptr->interest = ptr->balance * 0.04;
            else
                ptr->interest = ptr->balance * 0.02;

            printf("Interest Calculated!\n");
            break;

        case 5:
            printf("\nAccount Number : %d\n", ptr->accountnumber);
            printf("Balance        : %.2f\n", ptr->balance);
            printf("Interest       : %.2f\n", ptr->interest);
            printf("Final Amount   : %.2f\n", ptr->balance + ptr->interest);
            break;

        case 6:
            printf("Thank You! Program Ended.\n");
            break;

        default:
            printf("Invalid Choice!\n");
        }
    }

    return 0;
}
