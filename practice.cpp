#include <iostream>
#include <vector>
int continuous_sum(int num);
long long zeroFilledSubarray(std::vector<int> &nums);
long long zeroFilledSubarray(std::vector<int> &nums)
{
    int count{};
    long long result{};
    for (int i{}; i < nums.size(); i++)
    {
        if (nums[i] == 0)
        {
            count++;
        }
        if (nums[i] == 0 && nums[i + 1] != 0)
        {
            result += continuous_sum(count);
            count = 0;
        }
    }
    return result;
}
int continuous_sum(int num)
{
    int mult{0};
    for (int i{1}; i <= num; i++)
    {
        mult += i;
    }
    return mult;
}
int main()
{
    std::vector<int> someVect = {1,3,0,0,2,0,0,4};
    std::cout << "result is: "<< zeroFilledSubarray(someVect) << std::endl;
    return 0;
}