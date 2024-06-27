from dbutils.pooled_db import PooledDB
import pymysql
from data_process import pre_process
from utils.annotate_util import measure_time

# 创建数据库连接池
db_config = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "123456",
    "database": "gbgwy_v720_qy",
    "charset": "utf8mb4",
    "autocommit": True
}

@measure_time
def get_data_from_db():
    print(f'正在准备数据......')
    pool = Dbpool(db_config)
    conn = pool.conn
    cursor = conn.cursor()
    cursor.execute("select a0101,gender,nation,a0107,address,a0184,org,life,id from a01u limit 51000")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    print(f'准备数据完成......')
    return result


class Dbpool:

    def __init__(self, db_config):
        self.conn = None
        self.db_config = db_config
        self.init_connect()

    def connect(self):
        pool = PooledDB(
            creator=pymysql,
            mincached=1,
            maxcached=5,
            maxshared=5,
            maxconnections=10,
            **self.db_config
        )
        self.conn = pool.connection()

    def init_connect(self):
        self.connect()

if __name__ == '__main__':
    data = get_data()
    print(pre_process(data))