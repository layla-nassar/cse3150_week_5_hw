#include "fraction.h"
#include <utility>

Fraction::Fraction() : numer_(new int(0)), denom_(new int(1)) {
    std::cout << "I am in the default constructor" << std::endl;
}

Fraction::Fraction(int n, int d) : numer_(nullptr), denom_(nullptr) {
    std::cout << "I am in the custom constructor" << std::endl;
    if (d == 0) {
        throw std::runtime_error("Can't divide by zero!");
    }
    numer_ = new int(n);
    denom_ = new int(d);
}

Fraction::Fraction(const Fraction& other) : numer_(nullptr), denom_(nullptr) {
    std::cout << "I am in the copy constructor" << std::endl;
    other.ensure_not_null();
    numer_ = new int(*other.numer_);
    denom_ = new int(*other.denom_);
}

Fraction::Fraction(Fraction&& other) noexcept
    : numer_(other.numer_), denom_(other.denom_) {
    std::cout << "I am in the move constructor" << std::endl;
    other.numer_ = nullptr;
    other.denom_ = nullptr;
}

Fraction& Fraction::operator=(const Fraction& other) {
    std::cout << "I am in the assignment operator (lvalue)" << std::endl;
    if (this == &other) return *this;
    other.ensure_not_null();
    delete numer_;
    delete denom_;
    numer_ = new int(*other.numer_);
    denom_ = new int(*other.denom_);
    return *this;
}

Fraction& Fraction::operator=(Fraction&& other) noexcept {
    std::cout << "I am in the assignment operator (rvalue)" << std::endl;
    if (this == &other) return *this;
    delete numer_;
    delete denom_;
    numer_ = other.numer_;
    denom_ = other.denom_;
    other.numer_ = nullptr;
    other.denom_ = nullptr;
    return *this;
}

Fraction::~Fraction() {
    std::cout << "I am in the destructor" << std::endl;
    delete numer_;
    delete denom_;
    numer_ = nullptr;
    denom_ = nullptr;
}

Fraction operator+(const Fraction& a, const Fraction& b) {
    std::cout << "I am in the plus operator" << std::endl;
    a.ensure_not_null();
    b.ensure_not_null();
    int n = (*a.numer_) * (*b.denom_) + (*b.numer_) * (*a.denom_);
    int d = (*a.denom_) * (*b.denom_);
    return Fraction(n, d);
}

Fraction operator*(const Fraction& a, const Fraction& b) {
    std::cout << "I am in the multiplication operator" << std::endl;
    a.ensure_not_null();
    b.ensure_not_null();
    int n = (*a.numer_) * (*b.numer_);
    int d = (*a.denom_) * (*b.denom_);
    return Fraction(n, d);
}

std::ostream& operator<<(std::ostream& os, const Fraction& f) {
    std::cout << "I am in the << operator" << std::endl;
    f.ensure_not_null();
    os << *f.numer_ << "/" << *f.denom_;
    return os;
}

double Fraction::convertToDecimal() const {
    std::cout << "I am in the convertToDecimal" << std::endl;
    ensure_not_null();
    return static_cast<double>(*numer_) / static_cast<double>(*denom_);
}
