
all:

clean:

fclean:

re:

tables:
	echo "\033[0;36m[test move_tables]\033[0m"
	cd src/Rubik && python3 -m pre_compute.move_tables
	echo "\n\033[0;36m[test symmetry_tables]\033[0m"
	cd src/Rubik && python3 -m pre_compute.symmetry_tables
	echo "\n\033[0;36m[test pruning_tables]\033[0m"
	cd src/Rubik && python3 -m pre_compute.pruning_tables
	
.PHONY: all clean fclean re tables
.SILENT: all clean fclean re tables 