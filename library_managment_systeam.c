#include <stdio.h>
#include <string.h>

struct Book
{
    int bookId;
    char title[40];
    char author[30];
    float price;
    int issuedCount;
};

int main()
{
    struct Book library[10];
    int count = 0;
    int choice;

    do
    {
        printf("\n===== Smart Library System =====\n");
        printf("1. Add a new book\n");
        printf("2. Issue a book\n");
        printf("3. Return a book\n");
        printf("4. Display all books\n");
        printf("5. Display most issued book\n");
        printf("6. Delete a book by ID\n");
        printf("7. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice)
        {

        // 1. Add new book
        case 1:
        {
            if (count == 10)
            {
                printf("Library is full\n");
                break;
            }

            int id, i, duplicate = 0;
            printf("Enter Book ID: ");
            scanf("%d", &id);

            for (i = 0; i < count; i++)
            {
                if (library[i].bookId == id)
                {
                    duplicate = 1;
                    break;
                }
            }

            if (duplicate)
            {
                printf("Book ID already exists\n");
                break;
            }

            library[count].bookId = id;

            printf("Enter Title: ");
            scanf(" %[^\n]", library[count].title);

            printf("Enter Author: ");
            scanf(" %[^\n]", library[count].author);

            printf("Enter Price: ");
            scanf("%f", &library[count].price);

            if (library[count].price <= 0)
            {
                printf("Price must be greater than 0\n");
                break;
            }

            library[count].issuedCount = 0;
            count++;

            printf("Book added successfully\n");
            break;
        }

        // 2. Issue book
        case 2:
        {
            int id, i, found = 0;
            printf("Enter Book ID to issue: ");
            scanf("%d", &id);

            for (i = 0; i < count; i++)
            {
                if (library[i].bookId == id)
                {
                    library[i].issuedCount++;
                    printf("Book issued successfully\n");
                    found = 1;
                    break;
                }
            }

            if (!found)
                printf("Invalid Book ID\n");

            break;
        }

        // 3. Return book
        case 3:
        {
            int id, i, found = 0;
            printf("Enter Book ID to return: ");
            scanf("%d", &id);

            for (i = 0; i < count; i++)
            {
                if (library[i].bookId == id)
                {
                    found = 1;
                    if (library[i].issuedCount > 0)
                    {
                        library[i].issuedCount--;
                        printf("Book returned successfully\n");
                    }
                    else
                    {
                        printf("Book was not issued\n");
                    }
                    break;
                }
            }

            if (!found)
                printf("Invalid Book ID\n");

            break;
        }

        // 4. Display all books
        case 4:
        {
            if (count == 0)
            {
                printf("Library is empty\n");
                break;
            }

            printf("\nID   Title                Author             Price   Issued\n");
            printf("-------------------------------------------------------------\n");

            for (int i = 0; i < count; i++)
            {
                printf("%-4d %-20s %-18s %-7.2f %-5d\n",
                       library[i].bookId,
                       library[i].title,
                       library[i].author,
                       library[i].price,
                       library[i].issuedCount);
            }
            break;
        }

        // 5. Most issued book
        case 5:
        {
            if (count == 0)
            {
                printf("Library is empty\n");
                break;
            }

            int max = 0, index = -1;

            for (int i = 0; i < count; i++)
            {
                if (library[i].issuedCount > max)
                {
                    max = library[i].issuedCount;
                    index = i;
                }
                else if (library[i].issuedCount == max && max != 0)
                {
                    if (library[i].bookId < library[index].bookId)
                        index = i;
                }
            }

            if (max == 0)
            {
                printf("No book has been issued yet\n");
            }
            else
            {
                printf("Most Issued Book:\n");
                printf("ID: %d\nTitle: %s\nAuthor: %s\nIssued Count: %d\n",
                       library[index].bookId,
                       library[index].title,
                       library[index].author,
                       library[index].issuedCount);
            }
            break;
        }

        // 6. Delete book
        case 6:
        {
            int id, i, found = -1;
            printf("Enter Book ID to delete: ");
            scanf("%d", &id);

            for (i = 0; i < count; i++)
            {
                if (library[i].bookId == id)
                {
                    found = i;
                    break;
                }
            }

            if (found == -1)
            {
                printf("Book ID not found\n");
            }
            else
            {
                for (i = found; i < count - 1; i++)
                {
                    library[i] = library[i + 1];
                }
                count--;
                printf("Book deleted successfully\n");
            }
            break;
        }

        // 7. Exit
        case 7:
            printf("Program terminated\n");
            break;

        default:
            printf("Invalid choice\n");
        }

    } while (choice != 7);

    return 0;
}
