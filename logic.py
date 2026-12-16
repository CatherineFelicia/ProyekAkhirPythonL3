
import sqlite3
from config import DATABASE


class DatabaseManager:
    def __init__(self, database):
        self.database = database

    def create_tables(self):
        conn = sqlite3.connect(self.database)

        with conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS faqs (
                    faq_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question TEXT,
                    answer TEXT
                )
            ''')

            conn.execute('''
                CREATE TABLE IF NOT EXISTS tickets (
                    ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT,
                    question TEXT,
                    department TEXT,
                    status TEXT DEFAULT 'Open'
                )
            ''')

            conn.commit()

        self.insert_faqs()

    def insert_faqs(self):
        faqs = [
            (
                "Bagaimana cara saya melakukan pembelian?",
                'Untuk melakukan pembelian, silakan pilih barang yang Anda minati dan klik "Tambahkan ke Kartu Belanja". Kemudian, lanjutkan ke Keranjang Belanja dan ikuti petunjuk untuk menyelesaikan pembelian Anda.'
            ),
            (
                "Bagaimana saya dapat mengetahui status pesanan saya?",
                'Anda dapat mengetahui status pesanan Anda dengan masuk ke akun Anda di situs web kami dan membuka bagian "Pesanan Saya". Di sana, Anda akan melihat status pesanan Anda saat ini.'
            ),
            (
                "Bagaimana saya bisa membatalkan pesanan?",
                "Jika Anda ingin membatalkan pesanan, silakan hubungi tim layanan pelanggan kami sesegera mungkin. Kami akan berusaha sebaik mungkin untuk membantu Anda membatalkan pesanan sebelum pesanan dikirim."
            ),
            (
                "Apa yang harus saya lakukan jika pesanan tiba dalam keadaan rusak?",
                "Jika Anda menerima barang yang rusak, segera hubungi layanan pelanggan kami dan berikan foto kerusakannya. Kami akan membantu Anda menukar atau mengembalikan barang tersebut."
            ),
            (
                "Bagaimana cara menghubungi dukungan teknis?",
                "Anda dapat menghubungi dukungan teknis kami dengan menghubungi nomor telepon yang tersedia di situs web kami. Atau, Anda dapat menghubungi kami melalui chatbot kami."
            ),
            (
                "Bisakah saya mengubah metode pengiriman selama pembayaran?",
                "Ya, Anda dapat mengubah informasi pengiriman di halaman pembayaran. Metode pengiriman dan ketentuan yang tersedia akan dicantumkan di sana."
            )
        ]

        conn = sqlite3.connect(self.database)

        with conn:
            for question, answer in faqs:
                conn.execute('''
                    INSERT INTO faqs (question, answer)
                    SELECT ?, ?
                    WHERE NOT EXISTS (
                        SELECT 1 FROM faqs WHERE question = ?
                    )
                ''', (question, answer, question))

            conn.commit()

    def add_faq(self, question, answer):
        conn = sqlite3.connect(self.database)

        with conn:
            conn.execute(
                "INSERT INTO faqs (question, answer) VALUES (?, ?)",
                (question, answer)
            )
            conn.commit()

    def get_faqs(self):
        conn = sqlite3.connect(self.database)

        with conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM faqs ORDER BY faq_id")
            return cur.fetchall()

    def get_faq(self, faq_id):
        conn = sqlite3.connect(self.database)

        with conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM faqs WHERE faq_id = ?",
                (faq_id,)
            )
            return cur.fetchone()

    def add_ticket(self, user_id, question, department):
        conn = sqlite3.connect(self.database)

        with conn:
            conn.execute('''
                INSERT INTO tickets (user_id, question, department)
                VALUES (?, ?, ?)
            ''', (user_id, question, department))

            conn.commit()

    def get_tickets(self):
        conn = sqlite3.connect(self.database)

        with conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM tickets ORDER BY ticket_id")
            return cur.fetchall()

    def get_ticket(self, ticket_id):
        conn = sqlite3.connect(self.database)

        with conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM tickets WHERE ticket_id = ?",
                (ticket_id,)
            )
            return cur.fetchone()

    def update_status(self, ticket_id, status):
        conn = sqlite3.connect(self.database)

        with conn:
            conn.execute(
                "UPDATE tickets SET status = ? WHERE ticket_id = ?",
                (status, ticket_id)
            )
            conn.commit()


if __name__ == '__main__':
    manager = DatabaseManager(DATABASE)
    manager.create_tables()
    print("Database and FAQ data are ready!")
