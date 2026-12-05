#include <stdio.h>

int binary_search(const int values[], int lenght, int target) {
    int highest = lenght;
    int lowest = 0;

    while (lowest < highest) {
        int middle = (highest + lowest) / 2;
        if (values[middle] == target) {
            return middle;
        }
        if (target > values[middle]) {
            lowest = middle + 1;
        }
        else {
            highest = middle;
        }
    }

    return -1;

}

int main(void) {
    int values[] = {1, 3, 5, 7, 9, 11, 13, 15};

    printf("%d\n", binary_search(values, 8, 12));

    return 0;
}
