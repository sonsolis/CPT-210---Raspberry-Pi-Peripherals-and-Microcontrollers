#include <stdio.h>
#include <stdlib.h>

int main()
{
    int num = 10;

    // Create a pointer to an integer and set it to NULL
    //int* intPtr = NULL;

    int* intPtr = (int*)malloc(sizeof(int));

    intPtr = &num;
    // intPtr = (int) 2;

    // Try to dereference the NULL pointer
    // This will result in a undefined behavior
    int value = *intPtr;

    // Print the value (won't be reached due to undefined behavior)
    printf("Dereferenced Value: %d\n", value);

    //free(intPtr);

    //intPtr = NULL;

    return 0;
}
