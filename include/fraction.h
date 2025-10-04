#ifndef FRACTION_H
#define FRACTION_H

#include <iostream>
#include <stdexcept>
#include "abstract_decimal.h"

class Fraction : public Decimal {
private:
    int* numer_;
    int* denom_;

    void ensure_not_null() const {
        if (!numer_ || !denom_) {
            throw std::runtime_error("can't dereference null pointers");
        }
    }

public:
    Fraction();
    Fraction(int n, int d);
    Fraction(const Fraction& other);
    Fraction(Fraction&& other) noexcept;
    Fraction& operator=(const Fraction& other);
    Fraction& operator=(Fraction&& other) noexcept;
    ~Fraction();

    friend Fraction operator+(const Fraction& a, const Fraction& b);
    friend Fraction operator*(const Fraction& a, const Fraction& b);
    friend std::ostream& operator<<(std::ostream& os, const Fraction& f);

    double convertToDecimal() const override;
};

#endif // FRACTION_H
