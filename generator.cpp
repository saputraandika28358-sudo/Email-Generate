#include <iostream>
#include <random>
#include <string>

std::string makeEmail() {
    static const char chars[] =
        "abcdefghijklmnopqrstuvwxyz0123456789";
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dist(0, sizeof(chars) - 2);

    std::string name;
    for (int i = 0; i < 10; ++i)
        name += chars[dist(gen)];

    return name + "@example.local";
}

int main() {
    int count = 1;
    std::cout << "Jumlah email (1-5): ";
    std::cin >> count;

    if (count < 1) count = 1;
    if (count > 5) count = 5;

    for (int i = 0; i < count; ++i)
        std::cout << "- " << makeEmail() << "\n";

    std::cout << "\nSimulasi lokal saja; bukan akun email sungguhan.\n";
    return 0;
}
