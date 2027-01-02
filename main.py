import argparse
import truststore

truststore.inject_into_ssl()

from src.extraction import get_data
# CLI for the user to input the year and race
parser = argparse.ArgumentParser()


# get Year
parser.add_argument(
    "Year", type=int, help="The year you want to pull information from")

# get Circuit
parser.add_argument(
    "Circuit", help="The circuit you want to pull infomation from")


""" parser.add_argument("-Year", "-year", "--Year", "-Year", type=int, required=True,
                    help="The year you want to pull information from")
parser.add_argument("-Circuit", "-circuit", "--Circuit", "--circuit", type=str, required=True,
                    help="The circuit you want to pull infomation from") """

args = parser.parse_args()


print(args.Year)
print(args.Circuit)

data = get_data(args.Year, args.Circuit)
