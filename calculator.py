{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "c645b521",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Simple Command-Line Calculator\n",
      "Enter expressions like '3 + 4' or type 'q' to quit.\n",
      ">> q\n",
      "Goodbye!\n"
     ]
    }
   ],
   "source": [
    "def calculate(expression):\n",
    "    try:\n",
    "        tokens = expression.strip().split()\n",
    "        if len(tokens) != 3:\n",
    "            return \"Invalid format. Use: number operator number (e.g., 2 + 3)\"\n",
    "\n",
    "        num1, op, num2 = tokens\n",
    "        num1 = float(num1)\n",
    "        num2 = float(num2)\n",
    "\n",
    "        if op == '+':\n",
    "            return num1 + num2\n",
    "        elif op == '-':\n",
    "            return num1 - num2\n",
    "        elif op == '*':\n",
    "            return num1 * num2\n",
    "        elif op == '/':\n",
    "            if num2 == 0:\n",
    "                return \"Error: Division by zero\"\n",
    "            return num1 / num2\n",
    "        else:\n",
    "            return f\"Unsupported operator: {op}\"\n",
    "    except ValueError:\n",
    "        return \"Invalid numbers. Please enter numeric values.\"\n",
    "\n",
    "\n",
    "def main():\n",
    "    print(\"Simple Command-Line Calculator\")\n",
    "    print(\"Enter expressions like '3 + 4' or type 'q' to quit.\")\n",
    "    \n",
    "    while True:\n",
    "        user_input = input(\">> \")\n",
    "        if user_input.lower() == 'q':\n",
    "            print(\"Goodbye!\")\n",
    "            break\n",
    "        result = calculate(user_input)\n",
    "        print(\"= \", result)\n",
    "\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "14fb40f4",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.9.12"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
