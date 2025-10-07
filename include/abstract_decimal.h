// PR Pal Homework 5 submission branch

#ifndef ABSTRACT_DECIMAL_H
#define ABSTRACT_DECIMAL_H

class Decimal {
public:
    virtual ~Decimal() = default;
    virtual double convertToDecimal() const = 0;
};

#endif // ABSTRACT_DECIMAL_H
