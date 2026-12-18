import re
<<<<<<< HEAD
import math
import numpy
from typing import Dict
from mendeleev import element
import sympy as sp 
=======
from typing import Dict, List, Tuple
import numpy as np
from mendeleev import element
>>>>>>> e0f3516ce0c3818a69c32b54d33c30570f4b643a

class ChemFormulaParser:
    # Parsing chemical formulas including brackets
    @staticmethod
    def parseformula(formula: str) -> Dict[str, int]:
        """ AIM:-
        Parsing chemical formula into element counts. 
        Ex:- ChemFormulaParser.parseform("K4[Fe(CN)6]") -> {'K': 4, 'Fe': 1, 'C': 6, 'N': 6}
        """
<<<<<<< HEAD
        match = re.match(r"^(\d+)(.+)$", formula.strip())
        if match:
            first_coeff = int(match.group(1))
            formula_body = match.group(2)
        else:
            first_coeff = 1
            formula_body = formula.strip()
=======
>>>>>>> e0f3516ce0c3818a69c32b54d33c30570f4b643a

        # Step 1:- Convert sq. brackets into standard parentheses
        formula = formula.replace('[','(')
        formula = formula.replace(']',')')

        #Step 2:- Convert curly brackets into standard parentheses
        formula = formula.replace('{','(')
        formula = formula.replace('}',')')

        #Step 3:- Start with an empty dict
        stack = [{}]

        i = 0 # start tracking indice of string compound
        length = len(formula)

        while i < length:
            char = formula[i]

            #Case 1:- Opening brackets
            if char == '(':
                stack.append({})
                i += 1

            #Case 2:- Closing brackets tell closed section Fe2(SO4)3, meaning S->3 and O->4*3
            elif char == ')':
                if len(stack) <= 1: #In the case of showing error
                    raise ValueError("invalid closing of bracket at index number", i)

                i += 1
                start_num = i 

                #while loop is applying for numbers having 2 or 3 digits like C6H12O6
                while i<length and formula[i].isdigit(): 
                    i += 1

                """in chemistry, molecules sometimes have assigned value of them (liek H20, where H has 2)
                but then oxygen doesn't have any number behind it, doesn't mean its invalid, just means it has one atom"""
                if start_num < i:
                    multiplier = int(formula[start_num:i])
                else:
                    multiplier = 1

                inner_grp = stack.pop() # converting it into it's own dict
                parents_grp = stack[len(stack)-1]
                for element, count in inner_grp.items():
                    currcount = parents_grp.get(element,0)
                    parents_grp[element] = currcount + count * multiplier

            elif char.isupper(): # Upper letter means we found an element's symbol (O)
                start_element = i
                i += 1
                

                while i<length and formula[i].islower(): # the lowercase letter will be merged witht the element
                    i += 1
                element_symbol = formula[start_element:i]

                start_num = i
                while i < length and formula[i].isdigit():
                    i += 1

                if start_num < i:
                    element_count = int(formula[start_num:i])# FIX start_element -> start_num as python tries to slice the letter and converts it to a int which crashes it
                else:
                    element_count = 1

                # Add this element's count to the top of the stack
                current_group = stack[-1]
                current_group[element_symbol] = current_group.get(element_symbol, 0) + element_count

            else:
                i += 1

<<<<<<< HEAD
        return {k: v*first_coeff for k, v in stack[0].items()}
=======
        return stack[0]
>>>>>>> e0f3516ce0c3818a69c32b54d33c30570f4b643a

class moleSolver:
    @staticmethod
    def molar_mass(formula: str) -> float:
        elements = ChemFormulaParser.parseformula(formula)
        total_mass = 0.0

        # Look up the mass using mendeleev library
        for symbol, count in elements.items():
            el = element(symbol)
            total_mass += el.mass * count

        # FIXED: Un-indented return statement so it calculates the full molecule mass AFTER the loop finishes
        return total_mass

    @staticmethod
    def atomic_no(formula: str) -> list[int]:
        elements = ChemFormulaParser.parseformula(formula)
        atomic_no = []
        for symbol in elements.keys():
            el = element(symbol)
            atomic_no.append(el.atomic_number)

        return atomic_no

<<<<<<< HEAD
class chemreaction:
    @staticmethod
    def balance(
        reactants: list[str], products: list[str]) -> tuple[list[int], list[int]]:
        parsed_react = [ChemFormulaParser.parseformula(r) for r in reactants]
        parsed_product = [ChemFormulaParser.parseformula(p) for p in products]

        all_elements = sorted(set().union(*(d.keys()for d in parsed_react + parsed_product)))

        #Building a format:
        #for each element => (reactants atoms*coefficients) - (products atoms*coeff) must equal 0 for the equation to be balanced
        equation = []
        for el_sym in all_elements:
            lhs = [d.get(el_sym,0) for d in parsed_react]
            rhs = [-d.get(el_sym,0) for d in parsed_product]
            equation.append(lhs + rhs)

        solutions = sp.Matrix(equation).nullspace()
        if not solutions:
            raise ValueError("This equation is immpossible to balance")

        raw_vec = solutions[0]

        #SymPy often gives fractions, so converting into int via lcm method
        common_denominator = math.lcm(*(int(val.q) for val in raw_vec))
        whole_nums = [int(val*common_denominator) for val in raw_vec]
        #Ensuring values are postive
        if all(x <= 0 for x in whole_nums):
            whole_nums = [-x for x in whole_nums]
        #Get the greatest common divisor of the said no.
        divisor = math.gcd(*whole_nums)
        cleanum = [x // divisor for x in whole_nums]

        split = len(reactants)
        return cleanum[:split], cleanum[split:]

    @staticmethod
    def format_side(coeffs: list[int], formulas: list[str]) -> str:
        parts = []
        for c,f in zip(coeffs, formulas):
            prefix = str(c) if c > 1 else ""
            parts.append(f"{prefix}{f}")
        return " + ".join(parts)


    @staticmethod
    def chem_reaction():
        
        dict_reactant = {}
        dict_products = {}

        react_list = []
        product_list = []

=======
print("Hello, to the chemistry world!")
molecule = input("Enter the formula of your compound of choice: ")
print(ChemFormulaParser.parseformula(molecule))

# FIXED: Changed calculate_molar_mass to molar_mass to match your function definition above
print(f"Molar mass of {molecule}: {moleSolver.molar_mass(molecule)} g/mol")
print("Atomic numbers", molecule, ":", moleSolver.atomic_no(molecule))

class chemreaction:
    @staticmethod
    def chem_reaction():

        dict_reactant = {}
        dict_products = {}

>>>>>>> e0f3516ce0c3818a69c32b54d33c30570f4b643a
        """elements = ChemFormulaParser.parseformula(formula)
        elements2 = ChemFormulaParser.parseformula(formula)"""

        noreactants = int(input("How many reactants do you have in your reaction?"))
        noproducts = int(input("How many products do you have in your reaction?"))

<<<<<<< HEAD
        

        for _ in range(noreactants):
            reactant = input("Enter reactants formula:").strip()
            react_list.append(reactant)
            parsed = ChemFormulaParser.parseformula(reactant)
            for sym, count in parsed.items():
                dict_reactant[sym] = dict_reactant.get(sym, 0) + count

        for _ in range(noproducts):
            product = input("Enter product formula:").strip()
            product_list.append(product)
            parsed = ChemFormulaParser.parseformula(product)
            for sym, count in parsed.items():
                dict_products[sym] = dict_products.get(sym, 0) + count
=======
        for reactants in range (noreactants):
            reactants = input("Enter the reactant")
            parsedreactants = ChemFormulaParser.parseformula(reactants)
            for element, count in parsedreactants.items():
                dict_reactant[element] = (
                    dict_reactant.get(element, 0) + count
                )
                
                #using dict_reactant[elements] = count is only possible for single compounds as it is prone to overwrites
                # we use .get funct of dicts to prevent the code from crashing in case it tries to access an nonexistant key, which would have returned error
            
        for products in range (noproducts):
            products = input("Enter the products")
            parsedproducts = ChemFormulaParser.parseformula(products)
            for element, count in parsedproducts.items():
                dict_products[element] = (
                    dict_products.get(element, 0)  + count
                )
>>>>>>> e0f3516ce0c3818a69c32b54d33c30570f4b643a

        print("Reactants present include:- ", dict_reactant)
        print("Products present include:- ", dict_products)

        #we will be using sets and specifically an operation function of it called union operation of sets (denoted in math by U but in python with |)
        all_elements = set(dict_reactant.keys()) | set(dict_products.keys())
<<<<<<< HEAD
        for sym in all_elements:
            reactant_count = dict_reactant.get(sym, 0)
            product_count = dict_products.get(sym, 0)

            if reactant_count == product_count:
                print(f"{sym} is balanced!")
            else:
                print(f"{sym} is not balanced.")
                
        r_coeffs, p_coeffs = chemreaction.balance(react_list, product_list)
        lhs = chemreaction.format_side(r_coeffs, react_list)       
        rhs = chemreaction.format_side(p_coeffs, product_list)
        print(f"Balanced equations: {lhs} -> {rhs}")

if __name__ == "__main__":

    print("Hello, to the chemistry world!")
    molecule = input("Enter the formula of your compound of choice: ")
    print(ChemFormulaParser.parseformula(molecule))

    # FIXED: Changed calculate_molar_mass to molar_mass to match your function definition above
    print(f"Molar mass of {molecule}: {moleSolver.molar_mass(molecule)} g/mol")
    print("Atomic numbers", molecule, ":", moleSolver.atomic_no(molecule))
    chemreaction.chem_reaction()

=======
        
        for element in all_elements:
            reactant_count = dict_reactant.get(element, 0)
            product_count = dict_products.get(element, 0)


            if reactant_count == product_count:
                print(f"{element}is balanced!")
            else:
                print(f"{element} is not balanced.")
                
        # Here we have used nested loops to prevent repetition by asking the user for input, and adding the number of moles to mol_products/reactants
        # We can assume two cases, i) mol_products = mol_reactants and ii) mol_product != mole_reactants

        """if moles_products == moles_reactants:
            print("The reaction is already balanced!")
        else:
            print("The reaction is not balanced, hence we need to properly balance it using hit and trial method.")"""
            
                
chemreaction.chem_reaction()


            
>>>>>>> e0f3516ce0c3818a69c32b54d33c30570f4b643a
