#!/bin/sh
FILE=../data/achizitii.json
DB=../data/achizitii.db
echo "const autoritati =" > $FILE
sqlite3 $DB >>$FILE <<EOF
.mode json
select * from Clienti where id in ( select autoritate from Achizitii )
EOF

echo "const ani =" >> $FILE
sqlite3 $DB >>$FILE <<EOF
.mode json
select distinct strftime('%Y', data_finalizare) as an from Achizitii
EOF

echo "const clienti =" >> $FILE
sqlite3 $DB >>$FILE <<EOF
.mode json
select * from Clienti where id in ( select ofertant from Achizitii )
EOF

echo "const cpv =" >> $FILE
sqlite3 $DB >>$FILE <<EOF
.mode json
select * from CPV
EOF

echo "const stari =" >> $FILE
sqlite3 $DB >>$FILE <<EOF
.mode json
select * from Stari
EOF

echo "const achizitii =" >> $FILE
sqlite3 $DB >>$FILE <<EOF
.mode json
select * from Achizitii
EOF

