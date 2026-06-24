#include <iostream>
#include <string>
using namespace std;

class MovieTicket {
private:
    string customerName;
    string movieName;
    int seatNumber;
    float ticketPrice;
    static int totalTickets;

public:
    // Constructor - Ticket booked
    MovieTicket(string name, string movie, int seat, float price) {
        customerName = name;
        movieName = movie;
        seatNumber = seat;
        ticketPrice = price;
        totalTickets++;
        cout << "\n--- Ticket Booked Successfully ---" << endl;
        cout << "Customer : " << customerName << endl;
        cout << "Movie    : " << movieName << endl;
        cout << "Seat No  : " << seatNumber << endl;
        cout << "Price    : Rs. " << ticketPrice << endl;
    }

    // Destructor - Ticket cancelled or show completed
    ~MovieTicket() {
        cout << "\n--- Ticket Cancelled / Show Completed ---" << endl;
        cout << "Releasing seat " << seatNumber
             << " for movie \"" << movieName << "\"" << endl;
        cout << "Customer : " << customerName << endl;
        totalTickets--;
    }

    void displayTicket() {
        cout << "\n--- Ticket Details ---" << endl;
        cout << "Customer : " << customerName << endl;
        cout << "Movie    : " << movieName << endl;
        cout << "Seat No  : " << seatNumber << endl;
        cout << "Price    : Rs. " << ticketPrice << endl;
    }

    static void showTotalTickets() {
        cout << "\nTotal Active Tickets : " << totalTickets << endl;
    }
};

int MovieTicket::totalTickets = 0;

int main() {
    cout << "===== Movie Ticket Booking System =====" << endl;

    {
        MovieTicket ticket1("Azhaghu Maathavan M", "Leo", 15, 250.00);
        ticket1.displayTicket();
        MovieTicket::showTotalTickets();

        MovieTicket ticket2("Kumar", "Vikram", 22, 300.00);
        ticket2.displayTicket();
        MovieTicket::showTotalTickets();
    }

    cout << "\n===== All Shows Completed =====" << endl;
    MovieTicket::showTotalTickets();

    return 0;
}
