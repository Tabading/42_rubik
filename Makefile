
all:

clean:

fclean:

re:

tables:
	cd src/Rubik && python3 -m pre_compute.move_tables
	cd src/Rubik && python3 -m pre_compute.symmetry_tables
	
.PHONY: all clean fclean re tables
.SILENT: all clean fclean re tables 