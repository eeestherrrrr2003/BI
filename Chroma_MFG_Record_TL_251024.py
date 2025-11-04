#-*- coding:utf-8 -*-
import tkinter as tk, pandas as pd, os
from tkinter import *
from tkinter import ttk
import datetime, tkinter.messagebox
import datetime
import time
import csv
import pymssql
from datetime import timedelta
from multiprocessing import Process,Manager,Pool
import threading
from sqlalchemy import create_engine
from tkinter.messagebox import *
import win32api
import win32con
from tkinter import messagebox
from zeep import Client, Settings
import requests
from xml.etree import ElementTree as ET
from xml.dom import minidom
from tkinter import simpledialog,messagebox
aaaa1,aaaa2,aaaa3,aaaa4,aaaa5,aaaa6,aaaa7,aaaa8,aaaa9,aaaa10,aaaa11,aaaa12,aaaa13,aaaa14,aaaa15,aaaa16,aaaa17,aaaa18,aaaa19,aaaa20,aaaa21,aaaa22,aaaa23,aaaa24,aaaa25,aaaa26,aaaa27,aaaa28,aaaa29,aaaa30,aaaa31,aaaa32,=1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1
global cur
global con
try:
    con=pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
    cur=con.cursor()
except:
    1
def update_sql_1(ID):
    try:
        con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
        cur = con.cursor()
        delete = cur.execute("delete from table_1 where ID= %s", (ID))
        add = cur.execute('insert into table_1 (ID,Equ,Fix_ID,Fix_Position,WorkOrder,OperatorID,CarrierTotalDUT,RecipeName,PN,Start1,Start2,End1,End2,Status,Notes)\
                                   values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)', (ID, Equ, data.loc[ID,'Fix_ID'],data.loc[ID,'Fix_Position'],data.loc[ID,'WorkOrder'], data.loc[ID,'OperatorID'], data.loc[ID,'CarrierTotalDUT'], data.loc[ID,'RecipeName'], data.loc[ID,'PN'], data.loc[ID,'Start1'], data.loc[ID,'Start2'], data.loc[ID,'End1'], data.loc[ID,'End2'],data.loc[ID,'Status'], data.loc[ID,'Notes']))
        con.commit()
    except:
        1
def update_sql_2(run_time_start,work_time,x,y):
    try:
        global bbb
        con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
        # con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata', charset='utf8',autocommit=True)
        cur = con.cursor()
        a = cur.execute('update table_1 set Start2 = %s where ID = %s',(TimeStampToTime(run_time_start), Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        b = cur.execute('update table_1 set End1 = %s where ID = %s',(TimeStampToTime(work_time), Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        c = cur.execute('update table_1 set Status = %s where ID = %s',('Uninstalling', Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        d = cur.execute('update table_1 set Notes = %s where ID = %s',(bbb[(str(x + 1) + '_' + str(y + 1))][6].get(), Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        con.commit()
    except:
        1
def update_sql_3(x,y):
    try:
        global bbb
        con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
        cur = con.cursor()
        e = cur.execute('update table_1 set Notes = %s where ID = %s',(bbb[(str(x + 1) + '_' + str(y + 1))][6].get(), Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        con.commit()
    except:
        1
def update_sql_4(wo,recipename,equ,terminal_jcl_id,op_id,language,response):
    try:
        con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
        cur = con.cursor()
        add = cur.execute('insert into table_3 (WO,RecipeName,Machine,Terminal,OP,Language,Response)\
                                   values(%s,%s,%s,%s,%s,%s,%s)', (wo,recipename,equ,terminal_jcl_id,op_id,language,response))
        con.commit()
    except:
        1
def repair_sql(now,x,y):
    try:
        global bbb
        con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
        cur = con.cursor()
        delete = cur.execute("delete from table_1 where ID= %s", (Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        add = cur.execute('insert into table_1 (ID,Equ,Fix_ID,Fix_Position,WorkOrder,OperatorID,CarrierTotalDUT,RecipeName,PN,Start1,Start2,End1,End2,Status,Notes)\
                                           values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)', (
        Equ + "-" + str(x + 1) + '_' + str(y + 1), Equ, '', str(x + 1) + '_' + str(y + 1), '', '', '', '', '', str(now)[0:19], '', '', '', 'Repairing',bbb[(str(x + 1) + '_' + str(y + 1))][6].get()))
        con.commit()
    except:
        1
def end_sql(now,x,y):
    try:
        global bbb
        con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata',charset='utf8',autocommit=True)
        cur = con.cursor()
        a = cur.execute('update table_1 set End2 = %s where ID = %s',(str(now)[0:19], Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        b = cur.execute('update table_1 set Status = %s where ID = %s', ('Over', Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        # c = cur.execute('update table_1 set Notes = %s where ID = %s',(bbb[(str(x + 1) + '_' + str(y + 1))][6].get(), Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        d = cur.execute('insert into table_2 select * from table_1 where ID=%s',(Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        delete = cur.execute("delete from table_1 where ID= %s", (Equ + "-" + str(x + 1) + '_' + str(y + 1)))
        add = cur.execute('insert into table_1 (ID,Equ,Fix_ID,Fix_Position,WorkOrder,OperatorID,CarrierTotalDUT,RecipeName,PN,Start1,Start2,End1,End2,Status,Notes)\
                                               values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)', (
            Equ + "-" + str(x + 1) + '_' + str(y + 1), Equ, '', str(x + 1) + '_' + str(y + 1), '', '', '', '', '',
            str(now)[0:19], '', '', '', 'Idling', ''))
        con.commit()
    except:
        1


window4 = tk.Tk()
window4.title('Setting')
window4.geometry('600x300+100+0')
window4['background'] = 'white'

inputpath1 = tk.StringVar()
label1 = Label(window4, text='Equipment:')
label1.place(x=50, y=70)
entryname1 = ttk.Combobox(window4, textvariable=inputpath1, width=20)
entryname1['values'] = ('16#','17#','24#','29#','32#','33#','34#','35#','36#','37#','38#','39#','40#','41#','42#','43#','46#','47#','48#','49#','50#','51#','52#','54#','55#','56#','57#','58#','59#','62#','64#','65#','66#','67#','68#','79#','80#','81#','82#','83#')
entryname1.place(x=150, y=70)

inputpath2 = tk.StringVar()
label2 = Label(window4, text='Layers:')
label2.place(x=50, y=110)
entryname2 = ttk.Combobox(window4, textvariable=inputpath2, width=20)
entryname2['values'] = (7, 6, 5, 4, 3, 2, 1)
entryname2.place(x=150, y=110)
entryname2.current(0)

inputpath3 = tk.StringVar()
label3 = Label(window4, text='BI System:')
label3.place(x=50, y=150)
entryname3 = ttk.Combobox(window4, textvariable=inputpath3, width=20)
entryname3['values'] = (586040000)
entryname3.place(x=150, y=150)
entryname3.current(0)
def Add():
    global Equ,layer,BISys
    Equ = str(entryname1.get())
    layer = int(entryname2.get())
    BISys = str(entryname3.get())
    df_equ=pd.DataFrame()
    df_equ.to_csv(os.path.join(r'\\10.170.0.16\mfg\Optic Data\TX Data\Burn In Test\zidonghua\System\update',Equ+"_250527_"+str(datetime.datetime.now())[:10]+".csv"),index=None,encoding='utf_8_sig')
    tk.messagebox.showinfo('提示', '添加完成！')
    window4.destroy()
b1 = tk.Button(window4, text='Add', width=12, height=2, command=Add)
b1.place(x=350, y=100)
window4.mainloop()

path_dut=r'D:\Chroma\BISystem\DUTInformation'
path_save=r'D:\save\ing'
path_onlive=r'\\10.170.0.16\mfg\Optic Data\TX Data\Burn In Test\Chroma Test'
data=pd.DataFrame()

if os.path.exists(path_save):
    1
else:
    os.makedirs(path_save)
zzz={}

if os.path.exists(os.path.join(path_save,Equ+'.csv')):
    data = pd.read_csv(os.path.join(path_save,Equ+'.csv'))
    data1 = data.copy()
    data1.insert(0, 'ii', data1.Fix_Position)
    data1.set_index(['ii'], inplace=True)
    data1=data1.fillna("")
    zzz = data1.T.to_dict('list')
else:
    data=pd.DataFrame(columns=['ID','Equ','Fix_ID','Fix_Position','WorkOrder','OperatorID','CarrierTotalDUT','RecipeName','PN','Start1','Start2','End1','End2','Status','Notes'])
data.set_index(['ID'], inplace=True)

today = datetime.datetime.now()
window = tk.Tk()
window.title('生产记录登记表(251011)'+"-"+Equ)
width = win32api.GetSystemMetrics(win32con.SM_CXSCREEN)
height = win32api.GetSystemMetrics(win32con.SM_CYSCREEN)
window.geometry("%dx%d" % (width, height))
# window.geometry('800x4000+100+0')
window['background'] = 'white'
dut_1 = []

aaa = {}
bbb = {}
ccc={}
global Status_lists
Status_lists=[]
for i in range(0,28):
    Status_lists.append(1)

def TimeStampToTime(timestamp):
    timeStruct = time.localtime(timestamp)
    return time.strftime('%Y-%m-%d %H:%M:%S', timeStruct)
def find_newest_file(path_file,fix):
    file_list=[]
    for wj in os.listdir(path_file):
        if wj[-8:]==fix[-8:]:
            file_list.append(wj)
    file_list.sort(key=lambda fn: os.path.getmtime(os.path.join(path_file,fn)))
    file_newest=os.path.join(path_file,file_list[-1])
    return file_newest
def find_new_file(dir):
    file_lists = os.listdir(dir)
    file_lists.sort(key=lambda fn: os.path.getmtime(dir + "\\" + fn)
                         if not os.path.isdir(dir + "\\" + fn) else 0)
    file = os.path.join(dir, file_lists[-1])
    return os.path.join(dir,file)
def MFG_hour(recipe):
    H=1
    if 'Kink' in recipe or 'KINK' in recipe or '20hrs' in recipe:
        H=0.5
    elif '12hr' in recipe:
        H=8
    elif '20hr-231020' in recipe or '18hr' in recipe:
        H=14
    elif '20hr' in recipe:
        H=10
    elif '20h-250221' in recipe:
        H=10
    elif '48hr' in recipe:
        H=24
    elif '20H-250806' in recipe:
        H=10
    elif '24H-250806' in recipe:
        H=12
    elif '20H-251011' in recipe:
        H=2
    else:
        try:
            H=int(recipe.split("H")[0].split(" ")[-1])
        except:
            H = int(recipe.split("H-")[0].split(" ")[-1])
    return H
def qq(aa):
    return int(aa.split('-')[0])
def lv(df_lv):
    aa = list(set(list(df_lv['Test Stage'])))
    df_lv_1 = pd.DataFrame({'test stage': aa})
    df_lv_1.insert(0, 'pl', df_lv_1['test stage'].apply(lambda x: qq(x)))
    ROP = df_lv_1['test stage'].iloc[df_lv_1['pl'].idxmax(axis=0)]
    df_lv = df_lv[(df_lv['Test Stage'] == ROP)]
    lv_value = len(df_lv[(df_lv['Overall Result'] == 'PASS')]) / len(df_lv)
    if len(df_lv) >= 10:
        return lv_value
    else:
        return 1

def ROP1(dff):
    aa = list(set(list(dff['Test Stage'])))
    df_ROP_1 = pd.DataFrame({'test stage': aa})
    df_ROP_1.insert(0, 'pl', df_ROP_1['test stage'].apply(lambda x: qq(x)))
    ROP = df_ROP_1['test stage'].iloc[df_ROP_1['pl'].idxmax(axis=0)]
    return ROP

import logging
# 配置日志记录器
logger = logging.getLogger('my_logger')
logger.setLevel(logging.ERROR)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
# 创建一个文件处理器，将错误信息输出到日志文件中
# file_handler = logging.FileHandler(r'\\10.170.0.16\mfg\Optic Data\TX Data\Burn In Test\zidonghua\error.log')
file_handler = logging.FileHandler(r'D:\save\error.log')
file_handler.setLevel(logging.ERROR)
file_handler.setFormatter(formatter)
# 将文件处理器添加到日志记录器中
logger.addHandler(file_handler)

def panduan(path2_1):
    if "ACC" in path2_1:
        try:
            if int(path2_1.split("min")[0]) > 30:
                return 1
        except:
            return 0
    else:
        return 0
# list_POS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27,
#                     28, 29, 30, 31, 32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64]
dict_A00 = {1: '01', 2: '02', 3: '03', 4: '04', 5: '05', 6: '06', 7: '07', 8: '08', 9: '09', 10: '10', 11: '11',
        12: '12', 13: '13', 14: '14', 15: '15', 16: '16', 17: '17', 18: '18', 19: '19', 20: '20', 21: '21',
        22: '22', 23: '23', 24: '24', 25: '25', 26: '26', 27: '27', 28: '28', 29: '29', 30: '30', 31: '31',
        32: '32',33:'33',34:'34',35:'35',36:'36',37:'37',38:'38',39:'39',40:'40',41:'41',42:'42',43:'43',44:'44',45:'45',46:'46',47:'47',48:'48',49:'49',50:'50',51:'51',52:'52',53:'53',54:'54',55:'55',56:'56',57:'57',58:'58',59:'59',60:'60',61:'61',62:'62',63:'63',64:'64'}

def A00(path2, path3):
    try:
        # list_POS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27,
        #             28, 29, 30, 31, 32]
        data_hh,data_all,data_old = pd.DataFrame(),pd.DataFrame(),pd.DataFrame()
        data_h = pd.DataFrame({"Position": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,26, 27,28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,51, 52,53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64],
                               "BI_hour": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]})
        for path2_1 in os.listdir(path2):
            if panduan(path2_1):
                for path2_2 in os.listdir(os.path.join(path2, path2_1)):
                    df = pd.read_csv(os.path.join(path2, path2_1, path2_2), skiprows=6,on_bad_lines='skip', sep=',', lineterminator='\n')
                    data_hh = pd.concat([data_hh, df], axis=0)
        if len(data_hh) > 0:
            data_hh.sort_values(by="Time", inplace=True, ascending=True)
            smu_mount=data_hh.shape[1]
            list_BI_hour = []
            if smu_mount<500:
                list_POS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,26, 27,28, 29, 30, 31, 32]
                if data_hh.shape[1] > 400:
                    data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'EA_V(mV)_1',
                                       'EA_I(mA)_1', 'Pass/Fail2_1', 'Reverse_V(mV)_1', 'PD_P(mW)_1', 'Pass/Fail3_1',
                                       'Temperature1_1', 'Temperature2_1', 'Temperature3_1', 'Unnamed_1', 'Time_2',
                                       'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'EA_V(mV)_2', 'EA_I(mA)_2',
                                       'Pass/Fail2_2', 'Reverse_V(mV)_2', 'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2',
                                       'Temperature2_2', 'Temperature3_2', 'Unnamed_2', 'Time_3', 'LD_V(mV)_3',
                                       'LD_I(mA)_3', 'Pass/Fail1_3', 'EA_V(mV)_3', 'EA_I(mA)_3', 'Pass/Fail2_3',
                                       'Reverse_V(mV)_3', 'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3',
                                       'Temperature3_3', 'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4',
                                       'EA_V(mV)_4', 'EA_I(mA)_4', 'Pass/Fail2_4', 'Reverse_V(mV)_4', 'PD_P(mW)_4',
                                       'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4', 'Unnamed_4',
                                       'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'EA_V(mV)_5', 'EA_I(mA)_5',
                                       'Pass/Fail2_5', 'Reverse_V(mV)_5', 'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5',
                                       'Temperature2_5', 'Temperature3_5', 'Unnamed_5', 'Time_6', 'LD_V(mV)_6',
                                       'LD_I(mA)_6', 'Pass/Fail1_6', 'EA_V(mV)_6', 'EA_I(mA)_6', 'Pass/Fail2_6',
                                       'Reverse_V(mV)_6', 'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6',
                                       'Temperature3_6', 'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7',
                                       'EA_V(mV)_7', 'EA_I(mA)_7', 'Pass/Fail2_7', 'Reverse_V(mV)_7', 'PD_P(mW)_7',
                                       'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7', 'Unnamed_7',
                                       'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'EA_V(mV)_8', 'EA_I(mA)_8',
                                       'Pass/Fail2_8', 'Reverse_V(mV)_8', 'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8',
                                       'Temperature2_8', 'Temperature3_8', 'Unnamed_8', 'Time_9', 'LD_V(mV)_9',
                                       'LD_I(mA)_9', 'Pass/Fail1_9', 'EA_V(mV)_9', 'EA_I(mA)_9', 'Pass/Fail2_9',
                                       'Reverse_V(mV)_9', 'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9',
                                       'Temperature3_9', 'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10',
                                       'Pass/Fail1_10', 'EA_V(mV)_10', 'EA_I(mA)_10', 'Pass/Fail2_10', 'Reverse_V(mV)_10',
                                       'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10', 'Temperature2_10',
                                       'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11', 'LD_I(mA)_11',
                                       'Pass/Fail1_11', 'EA_V(mV)_11', 'EA_I(mA)_11', 'Pass/Fail2_11', 'Reverse_V(mV)_11',
                                       'PD_P(mW)_11', 'Pass/Fail3_11', 'Temperature1_11', 'Temperature2_11',
                                       'Temperature3_11', 'Unnamed_11', 'Time_12', 'LD_V(mV)_12', 'LD_I(mA)_12',
                                       'Pass/Fail1_12', 'EA_V(mV)_12', 'EA_I(mA)_12', 'Pass/Fail2_12', 'Reverse_V(mV)_12',
                                       'PD_P(mW)_12', 'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12',
                                       'Temperature3_12', 'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13',
                                       'Pass/Fail1_13', 'EA_V(mV)_13', 'EA_I(mA)_13', 'Pass/Fail2_13', 'Reverse_V(mV)_13',
                                       'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13', 'Temperature2_13',
                                       'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14', 'LD_I(mA)_14',
                                       'Pass/Fail1_14', 'EA_V(mV)_14', 'EA_I(mA)_14', 'Pass/Fail2_14', 'Reverse_V(mV)_14',
                                       'PD_P(mW)_14', 'Pass/Fail3_14', 'Temperature1_14', 'Temperature2_14',
                                       'Temperature3_14', 'Unnamed_14', 'Time_15', 'LD_V(mV)_15', 'LD_I(mA)_15',
                                       'Pass/Fail1_15', 'EA_V(mV)_15', 'EA_I(mA)_15', 'Pass/Fail2_15', 'Reverse_V(mV)_15',
                                       'PD_P(mW)_15', 'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15',
                                       'Temperature3_15', 'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16',
                                       'Pass/Fail1_16', 'EA_V(mV)_16', 'EA_I(mA)_16', 'Pass/Fail2_16', 'Reverse_V(mV)_16',
                                       'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16', 'Temperature2_16',
                                       'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17', 'LD_I(mA)_17',
                                       'Pass/Fail1_17', 'EA_V(mV)_17', 'EA_I(mA)_17', 'Pass/Fail2_17', 'Reverse_V(mV)_17',
                                       'PD_P(mW)_17', 'Pass/Fail3_17', 'Temperature1_17', 'Temperature2_17',
                                       'Temperature3_17', 'Unnamed_17', 'Time_18', 'LD_V(mV)_18', 'LD_I(mA)_18',
                                       'Pass/Fail1_18', 'EA_V(mV)_18', 'EA_I(mA)_18', 'Pass/Fail2_18', 'Reverse_V(mV)_18',
                                       'PD_P(mW)_18', 'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18',
                                       'Temperature3_18', 'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19',
                                       'Pass/Fail1_19', 'EA_V(mV)_19', 'EA_I(mA)_19', 'Pass/Fail2_19', 'Reverse_V(mV)_19',
                                       'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19', 'Temperature2_19',
                                       'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20', 'LD_I(mA)_20',
                                       'Pass/Fail1_20', 'EA_V(mV)_20', 'EA_I(mA)_20', 'Pass/Fail2_20', 'Reverse_V(mV)_20',
                                       'PD_P(mW)_20', 'Pass/Fail3_20', 'Temperature1_20', 'Temperature2_20',
                                       'Temperature3_20', 'Unnamed_20', 'Time_21', 'LD_V(mV)_21', 'LD_I(mA)_21',
                                       'Pass/Fail1_21', 'EA_V(mV)_21', 'EA_I(mA)_21', 'Pass/Fail2_21', 'Reverse_V(mV)_21',
                                       'PD_P(mW)_21', 'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21',
                                       'Temperature3_21', 'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22',
                                       'Pass/Fail1_22', 'EA_V(mV)_22', 'EA_I(mA)_22', 'Pass/Fail2_22', 'Reverse_V(mV)_22',
                                       'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22', 'Temperature2_22',
                                       'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23', 'LD_I(mA)_23',
                                       'Pass/Fail1_23', 'EA_V(mV)_23', 'EA_I(mA)_23', 'Pass/Fail2_23', 'Reverse_V(mV)_23',
                                       'PD_P(mW)_23', 'Pass/Fail3_23', 'Temperature1_23', 'Temperature2_23',
                                       'Temperature3_23', 'Unnamed_23', 'Time_24', 'LD_V(mV)_24', 'LD_I(mA)_24',
                                       'Pass/Fail1_24', 'EA_V(mV)_24', 'EA_I(mA)_24', 'Pass/Fail2_24', 'Reverse_V(mV)_24',
                                       'PD_P(mW)_24', 'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24',
                                       'Temperature3_24', 'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25',
                                       'Pass/Fail1_25', 'EA_V(mV)_25', 'EA_I(mA)_25', 'Pass/Fail2_25', 'Reverse_V(mV)_25',
                                       'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25', 'Temperature2_25',
                                       'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26', 'LD_I(mA)_26',
                                       'Pass/Fail1_26', 'EA_V(mV)_26', 'EA_I(mA)_26', 'Pass/Fail2_26', 'Reverse_V(mV)_26',
                                       'PD_P(mW)_26', 'Pass/Fail3_26', 'Temperature1_26', 'Temperature2_26',
                                       'Temperature3_26', 'Unnamed_26', 'Time_27', 'LD_V(mV)_27', 'LD_I(mA)_27',
                                       'Pass/Fail1_27', 'EA_V(mV)_27', 'EA_I(mA)_27', 'Pass/Fail2_27', 'Reverse_V(mV)_27',
                                       'PD_P(mW)_27', 'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27',
                                       'Temperature3_27', 'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28',
                                       'Pass/Fail1_28', 'EA_V(mV)_28', 'EA_I(mA)_28', 'Pass/Fail2_28', 'Reverse_V(mV)_28',
                                       'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28', 'Temperature2_28',
                                       'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29', 'LD_I(mA)_29',
                                       'Pass/Fail1_29', 'EA_V(mV)_29', 'EA_I(mA)_29', 'Pass/Fail2_29', 'Reverse_V(mV)_29',
                                       'PD_P(mW)_29', 'Pass/Fail3_29', 'Temperature1_29', 'Temperature2_29',
                                       'Temperature3_29', 'Unnamed_29', 'Time_30', 'LD_V(mV)_30', 'LD_I(mA)_30',
                                       'Pass/Fail1_30', 'EA_V(mV)_30', 'EA_I(mA)_30', 'Pass/Fail2_30', 'Reverse_V(mV)_30',
                                       'PD_P(mW)_30', 'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30',
                                       'Temperature3_30', 'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31',
                                       'Pass/Fail1_31', 'EA_V(mV)_31', 'EA_I(mA)_31', 'Pass/Fail2_31', 'Reverse_V(mV)_31',
                                       'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31', 'Temperature2_31',
                                       'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32', 'LD_I(mA)_32',
                                       'Pass/Fail1_32', 'EA_V(mV)_32', 'EA_I(mA)_32', 'Pass/Fail2_32', 'Reverse_V(mV)_32',
                                       'PD_P(mW)_32', 'Pass/Fail3_32', 'Temperature1_32', 'Temperature2_32',
                                       'Temperature3_32', 'Unnamed_32']
                else:
                    data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'Reverse_V(mV)_1',
                                       'PD_P(mW)_1', 'Pass/Fail3_1', 'Temperature1_1', 'Temperature2_1', 'Temperature3_1',
                                       'Unnamed_1', 'Time_2', 'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'Reverse_V(mV)_2',
                                       'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2', 'Temperature2_2', 'Temperature3_2',
                                       'Unnamed_2', 'Time_3', 'LD_V(mV)_3', 'LD_I(mA)_3', 'Pass/Fail1_3', 'Reverse_V(mV)_3',
                                       'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3', 'Temperature3_3',
                                       'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4', 'Reverse_V(mV)_4',
                                       'PD_P(mW)_4', 'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4',
                                       'Unnamed_4', 'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'Reverse_V(mV)_5',
                                       'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5', 'Temperature2_5', 'Temperature3_5',
                                       'Unnamed_5', 'Time_6', 'LD_V(mV)_6', 'LD_I(mA)_6', 'Pass/Fail1_6', 'Reverse_V(mV)_6',
                                       'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6', 'Temperature3_6',
                                       'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7', 'Reverse_V(mV)_7',
                                       'PD_P(mW)_7', 'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7',
                                       'Unnamed_7', 'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'Reverse_V(mV)_8',
                                       'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8', 'Temperature2_8', 'Temperature3_8',
                                       'Unnamed_8', 'Time_9', 'LD_V(mV)_9', 'LD_I(mA)_9', 'Pass/Fail1_9', 'Reverse_V(mV)_9',
                                       'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9', 'Temperature3_9',
                                       'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10', 'Pass/Fail1_10',
                                       'Reverse_V(mV)_10', 'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10',
                                       'Temperature2_10', 'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11',
                                       'LD_I(mA)_11', 'Pass/Fail1_11', 'Reverse_V(mV)_11', 'PD_P(mW)_11', 'Pass/Fail3_11',
                                       'Temperature1_11', 'Temperature2_11', 'Temperature3_11', 'Unnamed_11', 'Time_12',
                                       'LD_V(mV)_12', 'LD_I(mA)_12', 'Pass/Fail1_12', 'Reverse_V(mV)_12', 'PD_P(mW)_12',
                                       'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12', 'Temperature3_12',
                                       'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13', 'Pass/Fail1_13',
                                       'Reverse_V(mV)_13', 'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13',
                                       'Temperature2_13', 'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14',
                                       'LD_I(mA)_14', 'Pass/Fail1_14', 'Reverse_V(mV)_14', 'PD_P(mW)_14', 'Pass/Fail3_14',
                                       'Temperature1_14', 'Temperature2_14', 'Temperature3_14', 'Unnamed_14', 'Time_15',
                                       'LD_V(mV)_15', 'LD_I(mA)_15', 'Pass/Fail1_15', 'Reverse_V(mV)_15', 'PD_P(mW)_15',
                                       'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15', 'Temperature3_15',
                                       'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16', 'Pass/Fail1_16',
                                       'Reverse_V(mV)_16', 'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16',
                                       'Temperature2_16', 'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17',
                                       'LD_I(mA)_17', 'Pass/Fail1_17', 'Reverse_V(mV)_17', 'PD_P(mW)_17', 'Pass/Fail3_17',
                                       'Temperature1_17', 'Temperature2_17', 'Temperature3_17', 'Unnamed_17', 'Time_18',
                                       'LD_V(mV)_18', 'LD_I(mA)_18', 'Pass/Fail1_18', 'Reverse_V(mV)_18', 'PD_P(mW)_18',
                                       'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18', 'Temperature3_18',
                                       'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19', 'Pass/Fail1_19',
                                       'Reverse_V(mV)_19', 'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19',
                                       'Temperature2_19', 'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20',
                                       'LD_I(mA)_20', 'Pass/Fail1_20', 'Reverse_V(mV)_20', 'PD_P(mW)_20', 'Pass/Fail3_20',
                                       'Temperature1_20', 'Temperature2_20', 'Temperature3_20', 'Unnamed_20', 'Time_21',
                                       'LD_V(mV)_21', 'LD_I(mA)_21', 'Pass/Fail1_21', 'Reverse_V(mV)_21', 'PD_P(mW)_21',
                                       'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21', 'Temperature3_21',
                                       'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22', 'Pass/Fail1_22',
                                       'Reverse_V(mV)_22', 'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22',
                                       'Temperature2_22', 'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23',
                                       'LD_I(mA)_23', 'Pass/Fail1_23', 'Reverse_V(mV)_23', 'PD_P(mW)_23', 'Pass/Fail3_23',
                                       'Temperature1_23', 'Temperature2_23', 'Temperature3_23', 'Unnamed_23', 'Time_24',
                                       'LD_V(mV)_24', 'LD_I(mA)_24', 'Pass/Fail1_24', 'Reverse_V(mV)_24', 'PD_P(mW)_24',
                                       'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24', 'Temperature3_24',
                                       'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25', 'Pass/Fail1_25',
                                       'Reverse_V(mV)_25', 'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25',
                                       'Temperature2_25', 'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26',
                                       'LD_I(mA)_26', 'Pass/Fail1_26', 'Reverse_V(mV)_26', 'PD_P(mW)_26', 'Pass/Fail3_26',
                                       'Temperature1_26', 'Temperature2_26', 'Temperature3_26', 'Unnamed_26', 'Time_27',
                                       'LD_V(mV)_27', 'LD_I(mA)_27', 'Pass/Fail1_27', 'Reverse_V(mV)_27', 'PD_P(mW)_27',
                                       'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27', 'Temperature3_27',
                                       'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28', 'Pass/Fail1_28',
                                       'Reverse_V(mV)_28', 'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28',
                                       'Temperature2_28', 'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29',
                                       'LD_I(mA)_29', 'Pass/Fail1_29', 'Reverse_V(mV)_29', 'PD_P(mW)_29', 'Pass/Fail3_29',
                                       'Temperature1_29', 'Temperature2_29', 'Temperature3_29', 'Unnamed_29', 'Time_30',
                                       'LD_V(mV)_30', 'LD_I(mA)_30', 'Pass/Fail1_30', 'Reverse_V(mV)_30', 'PD_P(mW)_30',
                                       'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30', 'Temperature3_30',
                                       'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31', 'Pass/Fail1_31',
                                       'Reverse_V(mV)_31', 'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31',
                                       'Temperature2_31', 'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32',
                                       'LD_I(mA)_32', 'Pass/Fail1_32', 'Reverse_V(mV)_32', 'PD_P(mW)_32', 'Pass/Fail3_32',
                                       'Temperature1_32', 'Temperature2_32', 'Temperature3_32', 'Unnamed_32']
                # list_BI_hour = []
                for i in range(1, 33):
                    data_SN_i = data_hh[['Time_' + str(i), 'LD_V(mV)_' + str(i), 'LD_I(mA)_' + str(i), 'Pass/Fail1_' + str(i)]]
                    data_SN_i.columns = ['Time', 'LD_V(mV)', 'LD_I(mA)', 'Pass/Fail1']
                    BI_hour_i = len(data_SN_i[data_SN_i['Pass/Fail1'] == "Pass"])
                    list_BI_hour.append(BI_hour_i)
                data_h = pd.DataFrame({"Position": list_POS, "BI_hour": list_BI_hour})
            else:
                list_POS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,26, 27,28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,51, 52,53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64]

                if data_hh.shape[1] > 700 and data_hh.shape[1] < 800:
                    data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'Reverse_V(mV)_1',
                                       'PD_P(mW)_1', 'Pass/Fail3_1', 'Temperature1_1', 'Temperature2_1',
                                       'Temperature3_1',
                                       'Unnamed_1', 'Time_2', 'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2',
                                       'Reverse_V(mV)_2',
                                       'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2', 'Temperature2_2',
                                       'Temperature3_2',
                                       'Unnamed_2', 'Time_3', 'LD_V(mV)_3', 'LD_I(mA)_3', 'Pass/Fail1_3',
                                       'Reverse_V(mV)_3',
                                       'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3',
                                       'Temperature3_3',
                                       'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4',
                                       'Reverse_V(mV)_4',
                                       'PD_P(mW)_4', 'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4',
                                       'Temperature3_4',
                                       'Unnamed_4', 'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5',
                                       'Reverse_V(mV)_5',
                                       'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5', 'Temperature2_5',
                                       'Temperature3_5',
                                       'Unnamed_5', 'Time_6', 'LD_V(mV)_6', 'LD_I(mA)_6', 'Pass/Fail1_6',
                                       'Reverse_V(mV)_6',
                                       'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6',
                                       'Temperature3_6',
                                       'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7',
                                       'Reverse_V(mV)_7',
                                       'PD_P(mW)_7', 'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7',
                                       'Temperature3_7',
                                       'Unnamed_7', 'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8',
                                       'Reverse_V(mV)_8',
                                       'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8', 'Temperature2_8',
                                       'Temperature3_8',
                                       'Unnamed_8', 'Time_9', 'LD_V(mV)_9', 'LD_I(mA)_9', 'Pass/Fail1_9',
                                       'Reverse_V(mV)_9',
                                       'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9',
                                       'Temperature3_9',
                                       'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10', 'Pass/Fail1_10',
                                       'Reverse_V(mV)_10', 'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10',
                                       'Temperature2_10', 'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11',
                                       'LD_I(mA)_11', 'Pass/Fail1_11', 'Reverse_V(mV)_11', 'PD_P(mW)_11',
                                       'Pass/Fail3_11',
                                       'Temperature1_11', 'Temperature2_11', 'Temperature3_11', 'Unnamed_11', 'Time_12',
                                       'LD_V(mV)_12', 'LD_I(mA)_12', 'Pass/Fail1_12', 'Reverse_V(mV)_12', 'PD_P(mW)_12',
                                       'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12', 'Temperature3_12',
                                       'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13', 'Pass/Fail1_13',
                                       'Reverse_V(mV)_13', 'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13',
                                       'Temperature2_13', 'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14',
                                       'LD_I(mA)_14', 'Pass/Fail1_14', 'Reverse_V(mV)_14', 'PD_P(mW)_14',
                                       'Pass/Fail3_14',
                                       'Temperature1_14', 'Temperature2_14', 'Temperature3_14', 'Unnamed_14', 'Time_15',
                                       'LD_V(mV)_15', 'LD_I(mA)_15', 'Pass/Fail1_15', 'Reverse_V(mV)_15', 'PD_P(mW)_15',
                                       'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15', 'Temperature3_15',
                                       'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16', 'Pass/Fail1_16',
                                       'Reverse_V(mV)_16', 'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16',
                                       'Temperature2_16', 'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17',
                                       'LD_I(mA)_17', 'Pass/Fail1_17', 'Reverse_V(mV)_17', 'PD_P(mW)_17',
                                       'Pass/Fail3_17',
                                       'Temperature1_17', 'Temperature2_17', 'Temperature3_17', 'Unnamed_17', 'Time_18',
                                       'LD_V(mV)_18', 'LD_I(mA)_18', 'Pass/Fail1_18', 'Reverse_V(mV)_18', 'PD_P(mW)_18',
                                       'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18', 'Temperature3_18',
                                       'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19', 'Pass/Fail1_19',
                                       'Reverse_V(mV)_19', 'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19',
                                       'Temperature2_19', 'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20',
                                       'LD_I(mA)_20', 'Pass/Fail1_20', 'Reverse_V(mV)_20', 'PD_P(mW)_20',
                                       'Pass/Fail3_20',
                                       'Temperature1_20', 'Temperature2_20', 'Temperature3_20', 'Unnamed_20', 'Time_21',
                                       'LD_V(mV)_21', 'LD_I(mA)_21', 'Pass/Fail1_21', 'Reverse_V(mV)_21', 'PD_P(mW)_21',
                                       'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21', 'Temperature3_21',
                                       'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22', 'Pass/Fail1_22',
                                       'Reverse_V(mV)_22', 'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22',
                                       'Temperature2_22', 'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23',
                                       'LD_I(mA)_23', 'Pass/Fail1_23', 'Reverse_V(mV)_23', 'PD_P(mW)_23',
                                       'Pass/Fail3_23',
                                       'Temperature1_23', 'Temperature2_23', 'Temperature3_23', 'Unnamed_23', 'Time_24',
                                       'LD_V(mV)_24', 'LD_I(mA)_24', 'Pass/Fail1_24', 'Reverse_V(mV)_24', 'PD_P(mW)_24',
                                       'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24', 'Temperature3_24',
                                       'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25', 'Pass/Fail1_25',
                                       'Reverse_V(mV)_25', 'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25',
                                       'Temperature2_25', 'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26',
                                       'LD_I(mA)_26', 'Pass/Fail1_26', 'Reverse_V(mV)_26', 'PD_P(mW)_26',
                                       'Pass/Fail3_26',
                                       'Temperature1_26', 'Temperature2_26', 'Temperature3_26', 'Unnamed_26', 'Time_27',
                                       'LD_V(mV)_27', 'LD_I(mA)_27', 'Pass/Fail1_27', 'Reverse_V(mV)_27', 'PD_P(mW)_27',
                                       'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27', 'Temperature3_27',
                                       'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28', 'Pass/Fail1_28',
                                       'Reverse_V(mV)_28', 'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28',
                                       'Temperature2_28', 'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29',
                                       'LD_I(mA)_29', 'Pass/Fail1_29', 'Reverse_V(mV)_29', 'PD_P(mW)_29',
                                       'Pass/Fail3_29',
                                       'Temperature1_29', 'Temperature2_29', 'Temperature3_29', 'Unnamed_29', 'Time_30',
                                       'LD_V(mV)_30', 'LD_I(mA)_30', 'Pass/Fail1_30', 'Reverse_V(mV)_30', 'PD_P(mW)_30',
                                       'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30', 'Temperature3_30',
                                       'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31', 'Pass/Fail1_31',
                                       'Reverse_V(mV)_31', 'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31',
                                       'Temperature2_31', 'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32',
                                       'LD_I(mA)_32', 'Pass/Fail1_32', 'Reverse_V(mV)_32', 'PD_P(mW)_32',
                                       'Pass/Fail3_32',
                                       'Temperature1_32', 'Temperature2_32', 'Temperature3_32', 'Unnamed_32', 'Time_33',
                                       'LD_V(mV)_33', 'LD_I(mA)_33', 'Pass/Fail1_33', 'Reverse_V(mV)_33', 'PD_P(mW)_33',
                                       'Pass/Fail3_33', 'Temperature1_33', 'Temperature2_33', 'Temperature3_33',
                                       'Unnamed_33', 'Time_34', 'LD_V(mV)_34', 'LD_I(mA)_34', 'Pass/Fail1_34',
                                       'Reverse_V(mV)_34', 'PD_P(mW)_34', 'Pass/Fail3_34', 'Temperature1_34',
                                       'Temperature2_34', 'Temperature3_34', 'Unnamed_34', 'Time_35', 'LD_V(mV)_35',
                                       'LD_I(mA)_35', 'Pass/Fail1_35', 'Reverse_V(mV)_35', 'PD_P(mW)_35',
                                       'Pass/Fail3_35',
                                       'Temperature1_35', 'Temperature2_35', 'Temperature3_35', 'Unnamed_35', 'Time_36',
                                       'LD_V(mV)_36', 'LD_I(mA)_36', 'Pass/Fail1_36', 'Reverse_V(mV)_36', 'PD_P(mW)_36',
                                       'Pass/Fail3_36', 'Temperature1_36', 'Temperature2_36', 'Temperature3_36',
                                       'Unnamed_36', 'Time_37', 'LD_V(mV)_37', 'LD_I(mA)_37', 'Pass/Fail1_37',
                                       'Reverse_V(mV)_37', 'PD_P(mW)_37', 'Pass/Fail3_37', 'Temperature1_37',
                                       'Temperature2_37', 'Temperature3_37', 'Unnamed_37', 'Time_38', 'LD_V(mV)_38',
                                       'LD_I(mA)_38', 'Pass/Fail1_38', 'Reverse_V(mV)_38', 'PD_P(mW)_38',
                                       'Pass/Fail3_38',
                                       'Temperature1_38', 'Temperature2_38', 'Temperature3_38', 'Unnamed_38', 'Time_39',
                                       'LD_V(mV)_39', 'LD_I(mA)_39', 'Pass/Fail1_39', 'Reverse_V(mV)_39', 'PD_P(mW)_39',
                                       'Pass/Fail3_39', 'Temperature1_39', 'Temperature2_39', 'Temperature3_39',
                                       'Unnamed_39', 'Time_40', 'LD_V(mV)_40', 'LD_I(mA)_40', 'Pass/Fail1_40',
                                       'Reverse_V(mV)_40', 'PD_P(mW)_40', 'Pass/Fail3_40', 'Temperature1_40',
                                       'Temperature2_40', 'Temperature3_40', 'Unnamed_40', 'Time_41', 'LD_V(mV)_41',
                                       'LD_I(mA)_41', 'Pass/Fail1_41', 'Reverse_V(mV)_41', 'PD_P(mW)_41',
                                       'Pass/Fail3_41',
                                       'Temperature1_41', 'Temperature2_41', 'Temperature3_41', 'Unnamed_41', 'Time_42',
                                       'LD_V(mV)_42', 'LD_I(mA)_42', 'Pass/Fail1_42', 'Reverse_V(mV)_42', 'PD_P(mW)_42',
                                       'Pass/Fail3_42', 'Temperature1_42', 'Temperature2_42', 'Temperature3_42',
                                       'Unnamed_42', 'Time_43', 'LD_V(mV)_43', 'LD_I(mA)_43', 'Pass/Fail1_43',
                                       'Reverse_V(mV)_43', 'PD_P(mW)_43', 'Pass/Fail3_43', 'Temperature1_43',
                                       'Temperature2_43', 'Temperature3_43', 'Unnamed_43', 'Time_44', 'LD_V(mV)_44',
                                       'LD_I(mA)_44', 'Pass/Fail1_44', 'Reverse_V(mV)_44', 'PD_P(mW)_44',
                                       'Pass/Fail3_44',
                                       'Temperature1_44', 'Temperature2_44', 'Temperature3_44', 'Unnamed_44', 'Time_45',
                                       'LD_V(mV)_45', 'LD_I(mA)_45', 'Pass/Fail1_45', 'Reverse_V(mV)_45', 'PD_P(mW)_45',
                                       'Pass/Fail3_45', 'Temperature1_45', 'Temperature2_45', 'Temperature3_45',
                                       'Unnamed_45', 'Time_46', 'LD_V(mV)_46', 'LD_I(mA)_46', 'Pass/Fail1_46',
                                       'Reverse_V(mV)_46', 'PD_P(mW)_46', 'Pass/Fail3_46', 'Temperature1_46',
                                       'Temperature2_46', 'Temperature3_46', 'Unnamed_46', 'Time_47', 'LD_V(mV)_47',
                                       'LD_I(mA)_47', 'Pass/Fail1_47', 'Reverse_V(mV)_47', 'PD_P(mW)_47',
                                       'Pass/Fail3_47',
                                       'Temperature1_47', 'Temperature2_47', 'Temperature3_47', 'Unnamed_47', 'Time_48',
                                       'LD_V(mV)_48', 'LD_I(mA)_48', 'Pass/Fail1_48', 'Reverse_V(mV)_48', 'PD_P(mW)_48',
                                       'Pass/Fail3_48', 'Temperature1_48', 'Temperature2_48', 'Temperature3_48',
                                       'Unnamed_48', 'Time_49', 'LD_V(mV)_49', 'LD_I(mA)_49', 'Pass/Fail1_49',
                                       'Reverse_V(mV)_49', 'PD_P(mW)_49', 'Pass/Fail3_49', 'Temperature1_49',
                                       'Temperature2_49', 'Temperature3_49', 'Unnamed_49', 'Time_50', 'LD_V(mV)_50',
                                       'LD_I(mA)_50', 'Pass/Fail1_50', 'Reverse_V(mV)_50', 'PD_P(mW)_50',
                                       'Pass/Fail3_50',
                                       'Temperature1_50', 'Temperature2_50', 'Temperature3_50', 'Unnamed_50', 'Time_51',
                                       'LD_V(mV)_51', 'LD_I(mA)_51', 'Pass/Fail1_51', 'Reverse_V(mV)_51', 'PD_P(mW)_51',
                                       'Pass/Fail3_51', 'Temperature1_51', 'Temperature2_51', 'Temperature3_51',
                                       'Unnamed_51', 'Time_52', 'LD_V(mV)_52', 'LD_I(mA)_52', 'Pass/Fail1_52',
                                       'Reverse_V(mV)_52', 'PD_P(mW)_52', 'Pass/Fail3_52', 'Temperature1_52',
                                       'Temperature2_52', 'Temperature3_52', 'Unnamed_52', 'Time_53', 'LD_V(mV)_53',
                                       'LD_I(mA)_53', 'Pass/Fail1_53', 'Reverse_V(mV)_53', 'PD_P(mW)_53',
                                       'Pass/Fail3_53',
                                       'Temperature1_53', 'Temperature2_53', 'Temperature3_53', 'Unnamed_53', 'Time_54',
                                       'LD_V(mV)_54', 'LD_I(mA)_54', 'Pass/Fail1_54', 'Reverse_V(mV)_54', 'PD_P(mW)_54',
                                       'Pass/Fail3_54', 'Temperature1_54', 'Temperature2_54', 'Temperature3_54',
                                       'Unnamed_54', 'Time_55', 'LD_V(mV)_55', 'LD_I(mA)_55', 'Pass/Fail1_55',
                                       'Reverse_V(mV)_55', 'PD_P(mW)_55', 'Pass/Fail3_55', 'Temperature1_55',
                                       'Temperature2_55', 'Temperature3_55', 'Unnamed_55', 'Time_56', 'LD_V(mV)_56',
                                       'LD_I(mA)_56', 'Pass/Fail1_56', 'Reverse_V(mV)_56', 'PD_P(mW)_56',
                                       'Pass/Fail3_56',
                                       'Temperature1_56', 'Temperature2_56', 'Temperature3_56', 'Unnamed_56', 'Time_57',
                                       'LD_V(mV)_57', 'LD_I(mA)_57', 'Pass/Fail1_57', 'Reverse_V(mV)_57', 'PD_P(mW)_57',
                                       'Pass/Fail3_57', 'Temperature1_57', 'Temperature2_57', 'Temperature3_57',
                                       'Unnamed_57', 'Time_58', 'LD_V(mV)_58', 'LD_I(mA)_58', 'Pass/Fail1_58',
                                       'Reverse_V(mV)_58', 'PD_P(mW)_58', 'Pass/Fail3_58', 'Temperature1_58',
                                       'Temperature2_58', 'Temperature3_58', 'Unnamed_58', 'Time_59', 'LD_V(mV)_59',
                                       'LD_I(mA)_59', 'Pass/Fail1_59', 'Reverse_V(mV)_59', 'PD_P(mW)_59',
                                       'Pass/Fail3_59',
                                       'Temperature1_59', 'Temperature2_59', 'Temperature3_59', 'Unnamed_59', 'Time_60',
                                       'LD_V(mV)_60', 'LD_I(mA)_60', 'Pass/Fail1_60', 'Reverse_V(mV)_60', 'PD_P(mW)_60',
                                       'Pass/Fail3_60', 'Temperature1_60', 'Temperature2_60', 'Temperature3_60',
                                       'Unnamed_60', 'Time_61', 'LD_V(mV)_61', 'LD_I(mA)_61', 'Pass/Fail1_61',
                                       'Reverse_V(mV)_61', 'PD_P(mW)_61', 'Pass/Fail3_61', 'Temperature1_61',
                                       'Temperature2_61', 'Temperature3_61', 'Unnamed_61', 'Time_62', 'LD_V(mV)_62',
                                       'LD_I(mA)_62', 'Pass/Fail1_62', 'Reverse_V(mV)_62', 'PD_P(mW)_62',
                                       'Pass/Fail3_62',
                                       'Temperature1_62', 'Temperature2_62', 'Temperature3_62', 'Unnamed_62', 'Time_63',
                                       'LD_V(mV)_63', 'LD_I(mA)_63', 'Pass/Fail1_63', 'Reverse_V(mV)_63', 'PD_P(mW)_63',
                                       'Pass/Fail3_63', 'Temperature1_63', 'Temperature2_63', 'Temperature3_63',
                                       'Unnamed_63', 'Time_64', 'LD_V(mV)_64', 'LD_I(mA)_64', 'Pass/Fail1_64',
                                       'Reverse_V(mV)_64', 'PD_P(mW)_64', 'Pass/Fail3_64', 'Temperature1_64',
                                       'Temperature2_64', 'Temperature3_64', 'Unnamed_64']

                elif data_hh.shape[1] > 800:
                    data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'EA_V(mV)_1',
                                       'EA_I(mA)_1', 'Pass/Fail2_1', 'Reverse_V(mV)_1', 'PD_P(mW)_1', 'Pass/Fail3_1',
                                       'Temperature1_1', 'Temperature2_1', 'Temperature3_1', 'Unnamed_1', 'Time_2',
                                       'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'EA_V(mV)_2', 'EA_I(mA)_2',
                                       'Pass/Fail2_2', 'Reverse_V(mV)_2', 'PD_P(mW)_2', 'Pass/Fail3_2',
                                       'Temperature1_2',
                                       'Temperature2_2', 'Temperature3_2', 'Unnamed_2', 'Time_3', 'LD_V(mV)_3',
                                       'LD_I(mA)_3', 'Pass/Fail1_3', 'EA_V(mV)_3', 'EA_I(mA)_3', 'Pass/Fail2_3',
                                       'Reverse_V(mV)_3', 'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3',
                                       'Temperature2_3',
                                       'Temperature3_3', 'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4',
                                       'Pass/Fail1_4',
                                       'EA_V(mV)_4', 'EA_I(mA)_4', 'Pass/Fail2_4', 'Reverse_V(mV)_4', 'PD_P(mW)_4',
                                       'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4',
                                       'Unnamed_4',
                                       'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'EA_V(mV)_5', 'EA_I(mA)_5',
                                       'Pass/Fail2_5', 'Reverse_V(mV)_5', 'PD_P(mW)_5', 'Pass/Fail3_5',
                                       'Temperature1_5',
                                       'Temperature2_5', 'Temperature3_5', 'Unnamed_5', 'Time_6', 'LD_V(mV)_6',
                                       'LD_I(mA)_6', 'Pass/Fail1_6', 'EA_V(mV)_6', 'EA_I(mA)_6', 'Pass/Fail2_6',
                                       'Reverse_V(mV)_6', 'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6',
                                       'Temperature2_6',
                                       'Temperature3_6', 'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7',
                                       'Pass/Fail1_7',
                                       'EA_V(mV)_7', 'EA_I(mA)_7', 'Pass/Fail2_7', 'Reverse_V(mV)_7', 'PD_P(mW)_7',
                                       'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7',
                                       'Unnamed_7',
                                       'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'EA_V(mV)_8', 'EA_I(mA)_8',
                                       'Pass/Fail2_8', 'Reverse_V(mV)_8', 'PD_P(mW)_8', 'Pass/Fail3_8',
                                       'Temperature1_8',
                                       'Temperature2_8', 'Temperature3_8', 'Unnamed_8', 'Time_9', 'LD_V(mV)_9',
                                       'LD_I(mA)_9', 'Pass/Fail1_9', 'EA_V(mV)_9', 'EA_I(mA)_9', 'Pass/Fail2_9',
                                       'Reverse_V(mV)_9', 'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9',
                                       'Temperature2_9',
                                       'Temperature3_9', 'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10',
                                       'Pass/Fail1_10', 'EA_V(mV)_10', 'EA_I(mA)_10', 'Pass/Fail2_10',
                                       'Reverse_V(mV)_10',
                                       'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10', 'Temperature2_10',
                                       'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11', 'LD_I(mA)_11',
                                       'Pass/Fail1_11', 'EA_V(mV)_11', 'EA_I(mA)_11', 'Pass/Fail2_11',
                                       'Reverse_V(mV)_11',
                                       'PD_P(mW)_11', 'Pass/Fail3_11', 'Temperature1_11', 'Temperature2_11',
                                       'Temperature3_11', 'Unnamed_11', 'Time_12', 'LD_V(mV)_12', 'LD_I(mA)_12',
                                       'Pass/Fail1_12', 'EA_V(mV)_12', 'EA_I(mA)_12', 'Pass/Fail2_12',
                                       'Reverse_V(mV)_12',
                                       'PD_P(mW)_12', 'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12',
                                       'Temperature3_12', 'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13',
                                       'Pass/Fail1_13', 'EA_V(mV)_13', 'EA_I(mA)_13', 'Pass/Fail2_13',
                                       'Reverse_V(mV)_13',
                                       'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13', 'Temperature2_13',
                                       'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14', 'LD_I(mA)_14',
                                       'Pass/Fail1_14', 'EA_V(mV)_14', 'EA_I(mA)_14', 'Pass/Fail2_14',
                                       'Reverse_V(mV)_14',
                                       'PD_P(mW)_14', 'Pass/Fail3_14', 'Temperature1_14', 'Temperature2_14',
                                       'Temperature3_14', 'Unnamed_14', 'Time_15', 'LD_V(mV)_15', 'LD_I(mA)_15',
                                       'Pass/Fail1_15', 'EA_V(mV)_15', 'EA_I(mA)_15', 'Pass/Fail2_15',
                                       'Reverse_V(mV)_15',
                                       'PD_P(mW)_15', 'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15',
                                       'Temperature3_15', 'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16',
                                       'Pass/Fail1_16', 'EA_V(mV)_16', 'EA_I(mA)_16', 'Pass/Fail2_16',
                                       'Reverse_V(mV)_16',
                                       'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16', 'Temperature2_16',
                                       'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17', 'LD_I(mA)_17',
                                       'Pass/Fail1_17', 'EA_V(mV)_17', 'EA_I(mA)_17', 'Pass/Fail2_17',
                                       'Reverse_V(mV)_17',
                                       'PD_P(mW)_17', 'Pass/Fail3_17', 'Temperature1_17', 'Temperature2_17',
                                       'Temperature3_17', 'Unnamed_17', 'Time_18', 'LD_V(mV)_18', 'LD_I(mA)_18',
                                       'Pass/Fail1_18', 'EA_V(mV)_18', 'EA_I(mA)_18', 'Pass/Fail2_18',
                                       'Reverse_V(mV)_18',
                                       'PD_P(mW)_18', 'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18',
                                       'Temperature3_18', 'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19',
                                       'Pass/Fail1_19', 'EA_V(mV)_19', 'EA_I(mA)_19', 'Pass/Fail2_19',
                                       'Reverse_V(mV)_19',
                                       'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19', 'Temperature2_19',
                                       'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20', 'LD_I(mA)_20',
                                       'Pass/Fail1_20', 'EA_V(mV)_20', 'EA_I(mA)_20', 'Pass/Fail2_20',
                                       'Reverse_V(mV)_20',
                                       'PD_P(mW)_20', 'Pass/Fail3_20', 'Temperature1_20', 'Temperature2_20',
                                       'Temperature3_20', 'Unnamed_20', 'Time_21', 'LD_V(mV)_21', 'LD_I(mA)_21',
                                       'Pass/Fail1_21', 'EA_V(mV)_21', 'EA_I(mA)_21', 'Pass/Fail2_21',
                                       'Reverse_V(mV)_21',
                                       'PD_P(mW)_21', 'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21',
                                       'Temperature3_21', 'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22',
                                       'Pass/Fail1_22', 'EA_V(mV)_22', 'EA_I(mA)_22', 'Pass/Fail2_22',
                                       'Reverse_V(mV)_22',
                                       'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22', 'Temperature2_22',
                                       'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23', 'LD_I(mA)_23',
                                       'Pass/Fail1_23', 'EA_V(mV)_23', 'EA_I(mA)_23', 'Pass/Fail2_23',
                                       'Reverse_V(mV)_23',
                                       'PD_P(mW)_23', 'Pass/Fail3_23', 'Temperature1_23', 'Temperature2_23',
                                       'Temperature3_23', 'Unnamed_23', 'Time_24', 'LD_V(mV)_24', 'LD_I(mA)_24',
                                       'Pass/Fail1_24', 'EA_V(mV)_24', 'EA_I(mA)_24', 'Pass/Fail2_24',
                                       'Reverse_V(mV)_24',
                                       'PD_P(mW)_24', 'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24',
                                       'Temperature3_24', 'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25',
                                       'Pass/Fail1_25', 'EA_V(mV)_25', 'EA_I(mA)_25', 'Pass/Fail2_25',
                                       'Reverse_V(mV)_25',
                                       'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25', 'Temperature2_25',
                                       'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26', 'LD_I(mA)_26',
                                       'Pass/Fail1_26', 'EA_V(mV)_26', 'EA_I(mA)_26', 'Pass/Fail2_26',
                                       'Reverse_V(mV)_26',
                                       'PD_P(mW)_26', 'Pass/Fail3_26', 'Temperature1_26', 'Temperature2_26',
                                       'Temperature3_26', 'Unnamed_26', 'Time_27', 'LD_V(mV)_27', 'LD_I(mA)_27',
                                       'Pass/Fail1_27', 'EA_V(mV)_27', 'EA_I(mA)_27', 'Pass/Fail2_27',
                                       'Reverse_V(mV)_27',
                                       'PD_P(mW)_27', 'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27',
                                       'Temperature3_27', 'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28',
                                       'Pass/Fail1_28', 'EA_V(mV)_28', 'EA_I(mA)_28', 'Pass/Fail2_28',
                                       'Reverse_V(mV)_28',
                                       'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28', 'Temperature2_28',
                                       'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29', 'LD_I(mA)_29',
                                       'Pass/Fail1_29', 'EA_V(mV)_29', 'EA_I(mA)_29', 'Pass/Fail2_29',
                                       'Reverse_V(mV)_29',
                                       'PD_P(mW)_29', 'Pass/Fail3_29', 'Temperature1_29', 'Temperature2_29',
                                       'Temperature3_29', 'Unnamed_29', 'Time_30', 'LD_V(mV)_30', 'LD_I(mA)_30',
                                       'Pass/Fail1_30', 'EA_V(mV)_30', 'EA_I(mA)_30', 'Pass/Fail2_30',
                                       'Reverse_V(mV)_30',
                                       'PD_P(mW)_30', 'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30',
                                       'Temperature3_30', 'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31',
                                       'Pass/Fail1_31', 'EA_V(mV)_31', 'EA_I(mA)_31', 'Pass/Fail2_31',
                                       'Reverse_V(mV)_31',
                                       'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31', 'Temperature2_31',
                                       'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32', 'LD_I(mA)_32',
                                       'Pass/Fail1_32', 'EA_V(mV)_32', 'EA_I(mA)_32', 'Pass/Fail2_32',
                                       'Reverse_V(mV)_32',
                                       'PD_P(mW)_32', 'Pass/Fail3_32', 'Temperature1_32', 'Temperature2_32',
                                       'Temperature3_32', 'Unnamed_32', 'Time_33', 'LD_V(mV)_33', 'LD_I(mA)_33',
                                       'Pass/Fail1_33', 'EA_V(mV)_33', 'EA_I(mA)_33', 'Pass/Fail2_33',
                                       'Reverse_V(mV)_33',
                                       'PD_P(mW)_33', 'Pass/Fail3_33', 'Temperature1_33', 'Temperature2_33',
                                       'Temperature3_33', 'Unnamed_33', 'Time_34', 'LD_V(mV)_34', 'LD_I(mA)_34',
                                       'Pass/Fail1_34', 'EA_V(mV)_34', 'EA_I(mA)_34', 'Pass/Fail2_34',
                                       'Reverse_V(mV)_34',
                                       'PD_P(mW)_34', 'Pass/Fail3_34', 'Temperature1_34', 'Temperature2_34',
                                       'Temperature3_34', 'Unnamed_34', 'Time_35', 'LD_V(mV)_35', 'LD_I(mA)_35',
                                       'Pass/Fail1_35', 'EA_V(mV)_35', 'EA_I(mA)_35', 'Pass/Fail2_35',
                                       'Reverse_V(mV)_35',
                                       'PD_P(mW)_35', 'Pass/Fail3_35', 'Temperature1_35', 'Temperature2_35',
                                       'Temperature3_35', 'Unnamed_35', 'Time_36', 'LD_V(mV)_36', 'LD_I(mA)_36',
                                       'Pass/Fail1_36', 'EA_V(mV)_36', 'EA_I(mA)_36', 'Pass/Fail2_36',
                                       'Reverse_V(mV)_36',
                                       'PD_P(mW)_36', 'Pass/Fail3_36', 'Temperature1_36', 'Temperature2_36',
                                       'Temperature3_36', 'Unnamed_36', 'Time_37', 'LD_V(mV)_37', 'LD_I(mA)_37',
                                       'Pass/Fail1_37', 'EA_V(mV)_37', 'EA_I(mA)_37', 'Pass/Fail2_37',
                                       'Reverse_V(mV)_37',
                                       'PD_P(mW)_37', 'Pass/Fail3_37', 'Temperature1_37', 'Temperature2_37',
                                       'Temperature3_37', 'Unnamed_37', 'Time_38', 'LD_V(mV)_38', 'LD_I(mA)_38',
                                       'Pass/Fail1_38', 'EA_V(mV)_38', 'EA_I(mA)_38', 'Pass/Fail2_38',
                                       'Reverse_V(mV)_38',
                                       'PD_P(mW)_38', 'Pass/Fail3_38', 'Temperature1_38', 'Temperature2_38',
                                       'Temperature3_38', 'Unnamed_38', 'Time_39', 'LD_V(mV)_39', 'LD_I(mA)_39',
                                       'Pass/Fail1_39', 'EA_V(mV)_39', 'EA_I(mA)_39', 'Pass/Fail2_39',
                                       'Reverse_V(mV)_39',
                                       'PD_P(mW)_39', 'Pass/Fail3_39', 'Temperature1_39', 'Temperature2_39',
                                       'Temperature3_39', 'Unnamed_39', 'Time_40', 'LD_V(mV)_40', 'LD_I(mA)_40',
                                       'Pass/Fail1_40', 'EA_V(mV)_40', 'EA_I(mA)_40', 'Pass/Fail2_40',
                                       'Reverse_V(mV)_40',
                                       'PD_P(mW)_40', 'Pass/Fail3_40', 'Temperature1_40', 'Temperature2_40',
                                       'Temperature3_40', 'Unnamed_40', 'Time_41', 'LD_V(mV)_41', 'LD_I(mA)_41',
                                       'Pass/Fail1_41', 'EA_V(mV)_41', 'EA_I(mA)_41', 'Pass/Fail2_41',
                                       'Reverse_V(mV)_41',
                                       'PD_P(mW)_41', 'Pass/Fail3_41', 'Temperature1_41', 'Temperature2_41',
                                       'Temperature3_41', 'Unnamed_41', 'Time_42', 'LD_V(mV)_42', 'LD_I(mA)_42',
                                       'Pass/Fail1_42', 'EA_V(mV)_42', 'EA_I(mA)_42', 'Pass/Fail2_42',
                                       'Reverse_V(mV)_42',
                                       'PD_P(mW)_42', 'Pass/Fail3_42', 'Temperature1_42', 'Temperature2_42',
                                       'Temperature3_42', 'Unnamed_42', 'Time_43', 'LD_V(mV)_43', 'LD_I(mA)_43',
                                       'Pass/Fail1_43', 'EA_V(mV)_43', 'EA_I(mA)_43', 'Pass/Fail2_43',
                                       'Reverse_V(mV)_43',
                                       'PD_P(mW)_43', 'Pass/Fail3_43', 'Temperature1_43', 'Temperature2_43',
                                       'Temperature3_43', 'Unnamed_43', 'Time_44', 'LD_V(mV)_44', 'LD_I(mA)_44',
                                       'Pass/Fail1_44', 'EA_V(mV)_44', 'EA_I(mA)_44', 'Pass/Fail2_44',
                                       'Reverse_V(mV)_44',
                                       'PD_P(mW)_44', 'Pass/Fail3_44', 'Temperature1_44', 'Temperature2_44',
                                       'Temperature3_44', 'Unnamed_44', 'Time_45', 'LD_V(mV)_45', 'LD_I(mA)_45',
                                       'Pass/Fail1_45', 'EA_V(mV)_45', 'EA_I(mA)_45', 'Pass/Fail2_45',
                                       'Reverse_V(mV)_45',
                                       'PD_P(mW)_45', 'Pass/Fail3_45', 'Temperature1_45', 'Temperature2_45',
                                       'Temperature3_45', 'Unnamed_45', 'Time_46', 'LD_V(mV)_46', 'LD_I(mA)_46',
                                       'Pass/Fail1_46', 'EA_V(mV)_46', 'EA_I(mA)_46', 'Pass/Fail2_46',
                                       'Reverse_V(mV)_46',
                                       'PD_P(mW)_46', 'Pass/Fail3_46', 'Temperature1_46', 'Temperature2_46',
                                       'Temperature3_46', 'Unnamed_46', 'Time_47', 'LD_V(mV)_47', 'LD_I(mA)_47',
                                       'Pass/Fail1_47', 'EA_V(mV)_47', 'EA_I(mA)_47', 'Pass/Fail2_47',
                                       'Reverse_V(mV)_47',
                                       'PD_P(mW)_47', 'Pass/Fail3_47', 'Temperature1_47', 'Temperature2_47',
                                       'Temperature3_47', 'Unnamed_47', 'Time_48', 'LD_V(mV)_48', 'LD_I(mA)_48',
                                       'Pass/Fail1_48', 'EA_V(mV)_48', 'EA_I(mA)_48', 'Pass/Fail2_48',
                                       'Reverse_V(mV)_48',
                                       'PD_P(mW)_48', 'Pass/Fail3_48', 'Temperature1_48', 'Temperature2_48',
                                       'Temperature3_48', 'Unnamed_48', 'Time_49', 'LD_V(mV)_49', 'LD_I(mA)_49',
                                       'Pass/Fail1_49', 'EA_V(mV)_49', 'EA_I(mA)_49', 'Pass/Fail2_49',
                                       'Reverse_V(mV)_49',
                                       'PD_P(mW)_49', 'Pass/Fail3_49', 'Temperature1_49', 'Temperature2_49',
                                       'Temperature3_49', 'Unnamed_49', 'Time_50', 'LD_V(mV)_50', 'LD_I(mA)_50',
                                       'Pass/Fail1_50', 'EA_V(mV)_50', 'EA_I(mA)_50', 'Pass/Fail2_50',
                                       'Reverse_V(mV)_50',
                                       'PD_P(mW)_50', 'Pass/Fail3_50', 'Temperature1_50', 'Temperature2_50',
                                       'Temperature3_50', 'Unnamed_50', 'Time_51', 'LD_V(mV)_51', 'LD_I(mA)_51',
                                       'Pass/Fail1_51', 'EA_V(mV)_51', 'EA_I(mA)_51', 'Pass/Fail2_51',
                                       'Reverse_V(mV)_51',
                                       'PD_P(mW)_51', 'Pass/Fail3_51', 'Temperature1_51', 'Temperature2_51',
                                       'Temperature3_51', 'Unnamed_51', 'Time_52', 'LD_V(mV)_52', 'LD_I(mA)_52',
                                       'Pass/Fail1_52', 'EA_V(mV)_52', 'EA_I(mA)_52', 'Pass/Fail2_52',
                                       'Reverse_V(mV)_52',
                                       'PD_P(mW)_52', 'Pass/Fail3_52', 'Temperature1_52', 'Temperature2_52',
                                       'Temperature3_52', 'Unnamed_52', 'Time_53', 'LD_V(mV)_53', 'LD_I(mA)_53',
                                       'Pass/Fail1_53', 'EA_V(mV)_53', 'EA_I(mA)_53', 'Pass/Fail2_53',
                                       'Reverse_V(mV)_53',
                                       'PD_P(mW)_53', 'Pass/Fail3_53', 'Temperature1_53', 'Temperature2_53',
                                       'Temperature3_53', 'Unnamed_53', 'Time_54', 'LD_V(mV)_54', 'LD_I(mA)_54',
                                       'Pass/Fail1_54', 'EA_V(mV)_54', 'EA_I(mA)_54', 'Pass/Fail2_54',
                                       'Reverse_V(mV)_54',
                                       'PD_P(mW)_54', 'Pass/Fail3_54', 'Temperature1_54', 'Temperature2_54',
                                       'Temperature3_54', 'Unnamed_54', 'Time_55', 'LD_V(mV)_55', 'LD_I(mA)_55',
                                       'Pass/Fail1_55', 'EA_V(mV)_55', 'EA_I(mA)_55', 'Pass/Fail2_55',
                                       'Reverse_V(mV)_55',
                                       'PD_P(mW)_55', 'Pass/Fail3_55', 'Temperature1_55', 'Temperature2_55',
                                       'Temperature3_55', 'Unnamed_55', 'Time_56', 'LD_V(mV)_56', 'LD_I(mA)_56',
                                       'Pass/Fail1_56', 'EA_V(mV)_56', 'EA_I(mA)_56', 'Pass/Fail2_56',
                                       'Reverse_V(mV)_56',
                                       'PD_P(mW)_56', 'Pass/Fail3_56', 'Temperature1_56', 'Temperature2_56',
                                       'Temperature3_56', 'Unnamed_56', 'Time_57', 'LD_V(mV)_57', 'LD_I(mA)_57',
                                       'Pass/Fail1_57', 'EA_V(mV)_57', 'EA_I(mA)_57', 'Pass/Fail2_57',
                                       'Reverse_V(mV)_57',
                                       'PD_P(mW)_57', 'Pass/Fail3_57', 'Temperature1_57', 'Temperature2_57',
                                       'Temperature3_57', 'Unnamed_57', 'Time_58', 'LD_V(mV)_58', 'LD_I(mA)_58',
                                       'Pass/Fail1_58', 'EA_V(mV)_58', 'EA_I(mA)_58', 'Pass/Fail2_58',
                                       'Reverse_V(mV)_58',
                                       'PD_P(mW)_58', 'Pass/Fail3_58', 'Temperature1_58', 'Temperature2_58',
                                       'Temperature3_58', 'Unnamed_58', 'Time_59', 'LD_V(mV)_59', 'LD_I(mA)_59',
                                       'Pass/Fail1_59', 'EA_V(mV)_59', 'EA_I(mA)_59', 'Pass/Fail2_59',
                                       'Reverse_V(mV)_59',
                                       'PD_P(mW)_59', 'Pass/Fail3_59', 'Temperature1_59', 'Temperature2_59',
                                       'Temperature3_59', 'Unnamed_59', 'Time_60', 'LD_V(mV)_60', 'LD_I(mA)_60',
                                       'Pass/Fail1_60', 'EA_V(mV)_60', 'EA_I(mA)_60', 'Pass/Fail2_60',
                                       'Reverse_V(mV)_60',
                                       'PD_P(mW)_60', 'Pass/Fail3_60', 'Temperature1_60', 'Temperature2_60',
                                       'Temperature3_60', 'Unnamed_60', 'Time_61', 'LD_V(mV)_61', 'LD_I(mA)_61',
                                       'Pass/Fail1_61', 'EA_V(mV)_61', 'EA_I(mA)_61', 'Pass/Fail2_61',
                                       'Reverse_V(mV)_61',
                                       'PD_P(mW)_61', 'Pass/Fail3_61', 'Temperature1_61', 'Temperature2_61',
                                       'Temperature3_61', 'Unnamed_61', 'Time_62', 'LD_V(mV)_62', 'LD_I(mA)_62',
                                       'Pass/Fail1_62', 'EA_V(mV)_62', 'EA_I(mA)_62', 'Pass/Fail2_62',
                                       'Reverse_V(mV)_62',
                                       'PD_P(mW)_62', 'Pass/Fail3_62', 'Temperature1_62', 'Temperature2_62',
                                       'Temperature3_62', 'Unnamed_62', 'Time_63', 'LD_V(mV)_63', 'LD_I(mA)_63',
                                       'Pass/Fail1_63', 'EA_V(mV)_63', 'EA_I(mA)_63', 'Pass/Fail2_63',
                                       'Reverse_V(mV)_63',
                                       'PD_P(mW)_63', 'Pass/Fail3_63', 'Temperature1_63', 'Temperature2_63',
                                       'Temperature3_63', 'Unnamed_63', 'Time_64', 'LD_V(mV)_64', 'LD_I(mA)_64',
                                       'Pass/Fail1_64', 'EA_V(mV)_64', 'EA_I(mA)_64', 'Pass/Fail2_64',
                                       'Reverse_V(mV)_64',
                                       'PD_P(mW)_64', 'Pass/Fail3_64', 'Temperature1_64', 'Temperature2_64',
                                       'Temperature3_64', 'Unnamed_64']

                for i in range(1, 65):
                    data_SN_i = data_hh[
                        ['Time_' + str(i), 'LD_V(mV)_' + str(i), 'LD_I(mA)_' + str(i), 'Pass/Fail1_' + str(i)]]
                    data_SN_i.columns = ['Time', 'LD_V(mV)', 'LD_I(mA)', 'Pass/Fail1']
                    BI_hour_i = len(data_SN_i[data_SN_i['Pass/Fail1'] == "Pass"])
                    list_BI_hour.append(BI_hour_i)
                data_h = pd.DataFrame({"Position": list_POS, "BI_hour": list_BI_hour})

        for path_old in os.listdir(os.path.join(path2, path3)):
            data_old = pd.read_csv(os.path.join(path2, path3, path_old), on_bad_lines='skip', sep=',',lineterminator='\n')
            ROP = ROP1(data_old)
            data_all = data_old.merge(data_h, on="Position", how="left")

            if len(data_all[(data_all['Overall Failure Mode'] == 'ACC Fail') & (data_all['BI_hour'] == 0)])>0:
                data_sql = data_all[(data_all['Overall Failure Mode'] == 'ACC Fail') & (data_all['BI_hour'] == 0) & (data_all['Test Stage'] == ROP)]
                data_sql=data_sql[['WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID','Carrier ID','Fixture Position', 'Date','Time','PN', 'Recipe Name', 'Test Stage','LD Test Result', 'EA Test Result', 'Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode','BI_hour']]
                engine = create_engine('mssql+pymssql://TXadmin:TX%40admin2022@10.170.0.100/TXmydata')
                data_sql.to_sql('table_5', engine, if_exists='append', index=False)

                data_all.loc[(data_all['Overall Failure Mode'] == 'ACC Fail') & (data_all['BI_hour'] == 0), 'Overall Failure Mode'] = 'OPS LD Fail'
                data_all.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID','Carrier ID', 'BI System ID', 'Operator ID', 'Fixture Position', 'Date','Time', 'System Version', 'PN', 'Recipe Name', 'Test Stage','LD Test Result', 'EA Test Result', 'Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH','Iop', 'SE', 'Kink', 'Kink Current Point', 'P_max', 'P_mA', 'Vf_mA','Rs', 'DC ER(EA)', 'EA Current Slope', 'EA_I_V', 'Delta ITH','Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER', 'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I', 'Delta EA_V_I', 'DCER_Class', 'r', 'BI_hour']
                data_all = data_all.drop(['BI_hour','r'], axis=1)
                data_all['Position'] = data_all['Position'].map(dict_A00)
                data_all.to_csv(os.path.join(path2, path3, path_old), index=None, encoding='utf_8_sig')

                data_old=data_all

            data_old_ROP = data_old[(data_old['Test Stage'] == ROP)]
            data_old_ROP.insert(0, 'times', 0)
            data_old_ROP.insert(0, 'Result', data_old_ROP['Overall Failure Mode'])
            data_old_ROP['Result'].fillna("PASS", inplace=True)
            data_old_ROP = data_old_ROP[
                ['WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID', 'Fixture Position', 'Date',
                 'Time', 'PN', 'Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result', 'Overall Result',
                 'Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'times', 'Result']]

            try:
                max_date = data_old_ROP['Date'].max()
                data_old_ROP['Date'] = max_date
            except:
                1212

            if path_old[0:1] != 'R':
                engine = create_engine('mssql+pymssql://TXadmin:TX%40admin2022@10.170.0.100/TXmydata')
                data_old_ROP.to_sql('table_7', engine, if_exists='append', index=False)
            else:
                engine = create_engine('mssql+pymssql://TXadmin:TX%40admin2022@10.170.0.100/TXmydata')
                data_old_ROP.to_sql('table_8', engine, if_exists='append', index=False)

                try:
                    con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata', charset='utf8',autocommit=True)
                    cur = con.cursor()
                    for i in range(0,len(data_old_ROP)):
                        try:
                            a = cur.execute('update table_7 set Result = %s where SN = %s',(data_old_ROP['Result'].iloc[i],data_old_ROP['SN'].iloc[i]))
                            b = cur.execute('update table_7 set times = %s where SN = %s',(1,data_old_ROP['SN'].iloc[i]))
                        except Exception as e3:
                            logger.exception(data_old_ROP['SN'].iloc[i])
                            logger.exception(e3)
                    con.commit()
                except Exception as e2:
                    logger.exception(e2)
    except Exception as e1:
        logger.exception(path2)
        logger.exception(e1)
def A00_64(path2, path3):
    try:
        list_POS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27,
                    28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52,
                    53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64]
        data_hh,data_all,data_old = pd.DataFrame(),pd.DataFrame(),pd.DataFrame()
        data_h = pd.DataFrame({"Position": list_POS,"BI_hour": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0]})
        for path2_1 in os.listdir(path2):
            if panduan(path2_1):
                for path2_2 in os.listdir(os.path.join(path2, path2_1)):
                    df = pd.read_csv(os.path.join(path2, path2_1, path2_2), skiprows=6,on_bad_lines='skip', sep=',', lineterminator='\n')
                    data_hh = pd.concat([data_hh, df], axis=0)
        if len(data_hh) > 0:
            data_hh.sort_values(by="Time", inplace=True, ascending=True)
            if data_hh.shape[1] > 400 and data_hh.shape[1] < 500:
                data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'EA_V(mV)_1',
                                   'EA_I(mA)_1', 'Pass/Fail2_1', 'Reverse_V(mV)_1', 'PD_P(mW)_1', 'Pass/Fail3_1',
                                   'Temperature1_1', 'Temperature2_1', 'Temperature3_1', 'Unnamed_1', 'Time_2',
                                   'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'EA_V(mV)_2', 'EA_I(mA)_2',
                                   'Pass/Fail2_2', 'Reverse_V(mV)_2', 'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2',
                                   'Temperature2_2', 'Temperature3_2', 'Unnamed_2', 'Time_3', 'LD_V(mV)_3',
                                   'LD_I(mA)_3', 'Pass/Fail1_3', 'EA_V(mV)_3', 'EA_I(mA)_3', 'Pass/Fail2_3',
                                   'Reverse_V(mV)_3', 'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3',
                                   'Temperature3_3', 'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4',
                                   'EA_V(mV)_4', 'EA_I(mA)_4', 'Pass/Fail2_4', 'Reverse_V(mV)_4', 'PD_P(mW)_4',
                                   'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4', 'Unnamed_4',
                                   'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'EA_V(mV)_5', 'EA_I(mA)_5',
                                   'Pass/Fail2_5', 'Reverse_V(mV)_5', 'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5',
                                   'Temperature2_5', 'Temperature3_5', 'Unnamed_5', 'Time_6', 'LD_V(mV)_6',
                                   'LD_I(mA)_6', 'Pass/Fail1_6', 'EA_V(mV)_6', 'EA_I(mA)_6', 'Pass/Fail2_6',
                                   'Reverse_V(mV)_6', 'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6',
                                   'Temperature3_6', 'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7',
                                   'EA_V(mV)_7', 'EA_I(mA)_7', 'Pass/Fail2_7', 'Reverse_V(mV)_7', 'PD_P(mW)_7',
                                   'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7', 'Unnamed_7',
                                   'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'EA_V(mV)_8', 'EA_I(mA)_8',
                                   'Pass/Fail2_8', 'Reverse_V(mV)_8', 'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8',
                                   'Temperature2_8', 'Temperature3_8', 'Unnamed_8', 'Time_9', 'LD_V(mV)_9',
                                   'LD_I(mA)_9', 'Pass/Fail1_9', 'EA_V(mV)_9', 'EA_I(mA)_9', 'Pass/Fail2_9',
                                   'Reverse_V(mV)_9', 'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9',
                                   'Temperature3_9', 'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10',
                                   'Pass/Fail1_10', 'EA_V(mV)_10', 'EA_I(mA)_10', 'Pass/Fail2_10', 'Reverse_V(mV)_10',
                                   'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10', 'Temperature2_10',
                                   'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11', 'LD_I(mA)_11',
                                   'Pass/Fail1_11', 'EA_V(mV)_11', 'EA_I(mA)_11', 'Pass/Fail2_11', 'Reverse_V(mV)_11',
                                   'PD_P(mW)_11', 'Pass/Fail3_11', 'Temperature1_11', 'Temperature2_11',
                                   'Temperature3_11', 'Unnamed_11', 'Time_12', 'LD_V(mV)_12', 'LD_I(mA)_12',
                                   'Pass/Fail1_12', 'EA_V(mV)_12', 'EA_I(mA)_12', 'Pass/Fail2_12', 'Reverse_V(mV)_12',
                                   'PD_P(mW)_12', 'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12',
                                   'Temperature3_12', 'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13',
                                   'Pass/Fail1_13', 'EA_V(mV)_13', 'EA_I(mA)_13', 'Pass/Fail2_13', 'Reverse_V(mV)_13',
                                   'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13', 'Temperature2_13',
                                   'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14', 'LD_I(mA)_14',
                                   'Pass/Fail1_14', 'EA_V(mV)_14', 'EA_I(mA)_14', 'Pass/Fail2_14', 'Reverse_V(mV)_14',
                                   'PD_P(mW)_14', 'Pass/Fail3_14', 'Temperature1_14', 'Temperature2_14',
                                   'Temperature3_14', 'Unnamed_14', 'Time_15', 'LD_V(mV)_15', 'LD_I(mA)_15',
                                   'Pass/Fail1_15', 'EA_V(mV)_15', 'EA_I(mA)_15', 'Pass/Fail2_15', 'Reverse_V(mV)_15',
                                   'PD_P(mW)_15', 'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15',
                                   'Temperature3_15', 'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16',
                                   'Pass/Fail1_16', 'EA_V(mV)_16', 'EA_I(mA)_16', 'Pass/Fail2_16', 'Reverse_V(mV)_16',
                                   'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16', 'Temperature2_16',
                                   'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17', 'LD_I(mA)_17',
                                   'Pass/Fail1_17', 'EA_V(mV)_17', 'EA_I(mA)_17', 'Pass/Fail2_17', 'Reverse_V(mV)_17',
                                   'PD_P(mW)_17', 'Pass/Fail3_17', 'Temperature1_17', 'Temperature2_17',
                                   'Temperature3_17', 'Unnamed_17', 'Time_18', 'LD_V(mV)_18', 'LD_I(mA)_18',
                                   'Pass/Fail1_18', 'EA_V(mV)_18', 'EA_I(mA)_18', 'Pass/Fail2_18', 'Reverse_V(mV)_18',
                                   'PD_P(mW)_18', 'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18',
                                   'Temperature3_18', 'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19',
                                   'Pass/Fail1_19', 'EA_V(mV)_19', 'EA_I(mA)_19', 'Pass/Fail2_19', 'Reverse_V(mV)_19',
                                   'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19', 'Temperature2_19',
                                   'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20', 'LD_I(mA)_20',
                                   'Pass/Fail1_20', 'EA_V(mV)_20', 'EA_I(mA)_20', 'Pass/Fail2_20', 'Reverse_V(mV)_20',
                                   'PD_P(mW)_20', 'Pass/Fail3_20', 'Temperature1_20', 'Temperature2_20',
                                   'Temperature3_20', 'Unnamed_20', 'Time_21', 'LD_V(mV)_21', 'LD_I(mA)_21',
                                   'Pass/Fail1_21', 'EA_V(mV)_21', 'EA_I(mA)_21', 'Pass/Fail2_21', 'Reverse_V(mV)_21',
                                   'PD_P(mW)_21', 'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21',
                                   'Temperature3_21', 'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22',
                                   'Pass/Fail1_22', 'EA_V(mV)_22', 'EA_I(mA)_22', 'Pass/Fail2_22', 'Reverse_V(mV)_22',
                                   'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22', 'Temperature2_22',
                                   'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23', 'LD_I(mA)_23',
                                   'Pass/Fail1_23', 'EA_V(mV)_23', 'EA_I(mA)_23', 'Pass/Fail2_23', 'Reverse_V(mV)_23',
                                   'PD_P(mW)_23', 'Pass/Fail3_23', 'Temperature1_23', 'Temperature2_23',
                                   'Temperature3_23', 'Unnamed_23', 'Time_24', 'LD_V(mV)_24', 'LD_I(mA)_24',
                                   'Pass/Fail1_24', 'EA_V(mV)_24', 'EA_I(mA)_24', 'Pass/Fail2_24', 'Reverse_V(mV)_24',
                                   'PD_P(mW)_24', 'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24',
                                   'Temperature3_24', 'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25',
                                   'Pass/Fail1_25', 'EA_V(mV)_25', 'EA_I(mA)_25', 'Pass/Fail2_25', 'Reverse_V(mV)_25',
                                   'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25', 'Temperature2_25',
                                   'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26', 'LD_I(mA)_26',
                                   'Pass/Fail1_26', 'EA_V(mV)_26', 'EA_I(mA)_26', 'Pass/Fail2_26', 'Reverse_V(mV)_26',
                                   'PD_P(mW)_26', 'Pass/Fail3_26', 'Temperature1_26', 'Temperature2_26',
                                   'Temperature3_26', 'Unnamed_26', 'Time_27', 'LD_V(mV)_27', 'LD_I(mA)_27',
                                   'Pass/Fail1_27', 'EA_V(mV)_27', 'EA_I(mA)_27', 'Pass/Fail2_27', 'Reverse_V(mV)_27',
                                   'PD_P(mW)_27', 'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27',
                                   'Temperature3_27', 'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28',
                                   'Pass/Fail1_28', 'EA_V(mV)_28', 'EA_I(mA)_28', 'Pass/Fail2_28', 'Reverse_V(mV)_28',
                                   'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28', 'Temperature2_28',
                                   'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29', 'LD_I(mA)_29',
                                   'Pass/Fail1_29', 'EA_V(mV)_29', 'EA_I(mA)_29', 'Pass/Fail2_29', 'Reverse_V(mV)_29',
                                   'PD_P(mW)_29', 'Pass/Fail3_29', 'Temperature1_29', 'Temperature2_29',
                                   'Temperature3_29', 'Unnamed_29', 'Time_30', 'LD_V(mV)_30', 'LD_I(mA)_30',
                                   'Pass/Fail1_30', 'EA_V(mV)_30', 'EA_I(mA)_30', 'Pass/Fail2_30', 'Reverse_V(mV)_30',
                                   'PD_P(mW)_30', 'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30',
                                   'Temperature3_30', 'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31',
                                   'Pass/Fail1_31', 'EA_V(mV)_31', 'EA_I(mA)_31', 'Pass/Fail2_31', 'Reverse_V(mV)_31',
                                   'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31', 'Temperature2_31',
                                   'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32', 'LD_I(mA)_32',
                                   'Pass/Fail1_32', 'EA_V(mV)_32', 'EA_I(mA)_32', 'Pass/Fail2_32', 'Reverse_V(mV)_32',
                                   'PD_P(mW)_32', 'Pass/Fail3_32', 'Temperature1_32', 'Temperature2_32',
                                   'Temperature3_32', 'Unnamed_32']

            elif data_hh.shape[1] > 700 and data_hh.shape[1] < 800:
                data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'Reverse_V(mV)_1',
                                   'PD_P(mW)_1', 'Pass/Fail3_1', 'Temperature1_1', 'Temperature2_1', 'Temperature3_1',
                                   'Unnamed_1', 'Time_2', 'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'Reverse_V(mV)_2',
                                   'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2', 'Temperature2_2', 'Temperature3_2',
                                   'Unnamed_2', 'Time_3', 'LD_V(mV)_3', 'LD_I(mA)_3', 'Pass/Fail1_3', 'Reverse_V(mV)_3',
                                   'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3', 'Temperature3_3',
                                   'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4', 'Reverse_V(mV)_4',
                                   'PD_P(mW)_4', 'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4',
                                   'Unnamed_4', 'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'Reverse_V(mV)_5',
                                   'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5', 'Temperature2_5', 'Temperature3_5',
                                   'Unnamed_5', 'Time_6', 'LD_V(mV)_6', 'LD_I(mA)_6', 'Pass/Fail1_6', 'Reverse_V(mV)_6',
                                   'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6', 'Temperature3_6',
                                   'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7', 'Reverse_V(mV)_7',
                                   'PD_P(mW)_7', 'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7',
                                   'Unnamed_7', 'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'Reverse_V(mV)_8',
                                   'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8', 'Temperature2_8', 'Temperature3_8',
                                   'Unnamed_8', 'Time_9', 'LD_V(mV)_9', 'LD_I(mA)_9', 'Pass/Fail1_9', 'Reverse_V(mV)_9',
                                   'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9', 'Temperature3_9',
                                   'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10', 'Pass/Fail1_10',
                                   'Reverse_V(mV)_10', 'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10',
                                   'Temperature2_10', 'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11',
                                   'LD_I(mA)_11', 'Pass/Fail1_11', 'Reverse_V(mV)_11', 'PD_P(mW)_11', 'Pass/Fail3_11',
                                   'Temperature1_11', 'Temperature2_11', 'Temperature3_11', 'Unnamed_11', 'Time_12',
                                   'LD_V(mV)_12', 'LD_I(mA)_12', 'Pass/Fail1_12', 'Reverse_V(mV)_12', 'PD_P(mW)_12',
                                   'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12', 'Temperature3_12',
                                   'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13', 'Pass/Fail1_13',
                                   'Reverse_V(mV)_13', 'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13',
                                   'Temperature2_13', 'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14',
                                   'LD_I(mA)_14', 'Pass/Fail1_14', 'Reverse_V(mV)_14', 'PD_P(mW)_14', 'Pass/Fail3_14',
                                   'Temperature1_14', 'Temperature2_14', 'Temperature3_14', 'Unnamed_14', 'Time_15',
                                   'LD_V(mV)_15', 'LD_I(mA)_15', 'Pass/Fail1_15', 'Reverse_V(mV)_15', 'PD_P(mW)_15',
                                   'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15', 'Temperature3_15',
                                   'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16', 'Pass/Fail1_16',
                                   'Reverse_V(mV)_16', 'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16',
                                   'Temperature2_16', 'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17',
                                   'LD_I(mA)_17', 'Pass/Fail1_17', 'Reverse_V(mV)_17', 'PD_P(mW)_17', 'Pass/Fail3_17',
                                   'Temperature1_17', 'Temperature2_17', 'Temperature3_17', 'Unnamed_17', 'Time_18',
                                   'LD_V(mV)_18', 'LD_I(mA)_18', 'Pass/Fail1_18', 'Reverse_V(mV)_18', 'PD_P(mW)_18',
                                   'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18', 'Temperature3_18',
                                   'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19', 'Pass/Fail1_19',
                                   'Reverse_V(mV)_19', 'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19',
                                   'Temperature2_19', 'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20',
                                   'LD_I(mA)_20', 'Pass/Fail1_20', 'Reverse_V(mV)_20', 'PD_P(mW)_20', 'Pass/Fail3_20',
                                   'Temperature1_20', 'Temperature2_20', 'Temperature3_20', 'Unnamed_20', 'Time_21',
                                   'LD_V(mV)_21', 'LD_I(mA)_21', 'Pass/Fail1_21', 'Reverse_V(mV)_21', 'PD_P(mW)_21',
                                   'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21', 'Temperature3_21',
                                   'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22', 'Pass/Fail1_22',
                                   'Reverse_V(mV)_22', 'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22',
                                   'Temperature2_22', 'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23',
                                   'LD_I(mA)_23', 'Pass/Fail1_23', 'Reverse_V(mV)_23', 'PD_P(mW)_23', 'Pass/Fail3_23',
                                   'Temperature1_23', 'Temperature2_23', 'Temperature3_23', 'Unnamed_23', 'Time_24',
                                   'LD_V(mV)_24', 'LD_I(mA)_24', 'Pass/Fail1_24', 'Reverse_V(mV)_24', 'PD_P(mW)_24',
                                   'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24', 'Temperature3_24',
                                   'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25', 'Pass/Fail1_25',
                                   'Reverse_V(mV)_25', 'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25',
                                   'Temperature2_25', 'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26',
                                   'LD_I(mA)_26', 'Pass/Fail1_26', 'Reverse_V(mV)_26', 'PD_P(mW)_26', 'Pass/Fail3_26',
                                   'Temperature1_26', 'Temperature2_26', 'Temperature3_26', 'Unnamed_26', 'Time_27',
                                   'LD_V(mV)_27', 'LD_I(mA)_27', 'Pass/Fail1_27', 'Reverse_V(mV)_27', 'PD_P(mW)_27',
                                   'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27', 'Temperature3_27',
                                   'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28', 'Pass/Fail1_28',
                                   'Reverse_V(mV)_28', 'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28',
                                   'Temperature2_28', 'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29',
                                   'LD_I(mA)_29', 'Pass/Fail1_29', 'Reverse_V(mV)_29', 'PD_P(mW)_29', 'Pass/Fail3_29',
                                   'Temperature1_29', 'Temperature2_29', 'Temperature3_29', 'Unnamed_29', 'Time_30',
                                   'LD_V(mV)_30', 'LD_I(mA)_30', 'Pass/Fail1_30', 'Reverse_V(mV)_30', 'PD_P(mW)_30',
                                   'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30', 'Temperature3_30',
                                   'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31', 'Pass/Fail1_31',
                                   'Reverse_V(mV)_31', 'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31',
                                   'Temperature2_31', 'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32',
                                   'LD_I(mA)_32', 'Pass/Fail1_32', 'Reverse_V(mV)_32', 'PD_P(mW)_32', 'Pass/Fail3_32',
                                   'Temperature1_32', 'Temperature2_32', 'Temperature3_32', 'Unnamed_32', 'Time_33',
                                   'LD_V(mV)_33', 'LD_I(mA)_33', 'Pass/Fail1_33', 'Reverse_V(mV)_33', 'PD_P(mW)_33',
                                   'Pass/Fail3_33', 'Temperature1_33', 'Temperature2_33', 'Temperature3_33',
                                   'Unnamed_33', 'Time_34', 'LD_V(mV)_34', 'LD_I(mA)_34', 'Pass/Fail1_34',
                                   'Reverse_V(mV)_34', 'PD_P(mW)_34', 'Pass/Fail3_34', 'Temperature1_34',
                                   'Temperature2_34', 'Temperature3_34', 'Unnamed_34', 'Time_35', 'LD_V(mV)_35',
                                   'LD_I(mA)_35', 'Pass/Fail1_35', 'Reverse_V(mV)_35', 'PD_P(mW)_35', 'Pass/Fail3_35',
                                   'Temperature1_35', 'Temperature2_35', 'Temperature3_35', 'Unnamed_35', 'Time_36',
                                   'LD_V(mV)_36', 'LD_I(mA)_36', 'Pass/Fail1_36', 'Reverse_V(mV)_36', 'PD_P(mW)_36',
                                   'Pass/Fail3_36', 'Temperature1_36', 'Temperature2_36', 'Temperature3_36',
                                   'Unnamed_36', 'Time_37', 'LD_V(mV)_37', 'LD_I(mA)_37', 'Pass/Fail1_37',
                                   'Reverse_V(mV)_37', 'PD_P(mW)_37', 'Pass/Fail3_37', 'Temperature1_37',
                                   'Temperature2_37', 'Temperature3_37', 'Unnamed_37', 'Time_38', 'LD_V(mV)_38',
                                   'LD_I(mA)_38', 'Pass/Fail1_38', 'Reverse_V(mV)_38', 'PD_P(mW)_38', 'Pass/Fail3_38',
                                   'Temperature1_38', 'Temperature2_38', 'Temperature3_38', 'Unnamed_38', 'Time_39',
                                   'LD_V(mV)_39', 'LD_I(mA)_39', 'Pass/Fail1_39', 'Reverse_V(mV)_39', 'PD_P(mW)_39',
                                   'Pass/Fail3_39', 'Temperature1_39', 'Temperature2_39', 'Temperature3_39',
                                   'Unnamed_39', 'Time_40', 'LD_V(mV)_40', 'LD_I(mA)_40', 'Pass/Fail1_40',
                                   'Reverse_V(mV)_40', 'PD_P(mW)_40', 'Pass/Fail3_40', 'Temperature1_40',
                                   'Temperature2_40', 'Temperature3_40', 'Unnamed_40', 'Time_41', 'LD_V(mV)_41',
                                   'LD_I(mA)_41', 'Pass/Fail1_41', 'Reverse_V(mV)_41', 'PD_P(mW)_41', 'Pass/Fail3_41',
                                   'Temperature1_41', 'Temperature2_41', 'Temperature3_41', 'Unnamed_41', 'Time_42',
                                   'LD_V(mV)_42', 'LD_I(mA)_42', 'Pass/Fail1_42', 'Reverse_V(mV)_42', 'PD_P(mW)_42',
                                   'Pass/Fail3_42', 'Temperature1_42', 'Temperature2_42', 'Temperature3_42',
                                   'Unnamed_42', 'Time_43', 'LD_V(mV)_43', 'LD_I(mA)_43', 'Pass/Fail1_43',
                                   'Reverse_V(mV)_43', 'PD_P(mW)_43', 'Pass/Fail3_43', 'Temperature1_43',
                                   'Temperature2_43', 'Temperature3_43', 'Unnamed_43', 'Time_44', 'LD_V(mV)_44',
                                   'LD_I(mA)_44', 'Pass/Fail1_44', 'Reverse_V(mV)_44', 'PD_P(mW)_44', 'Pass/Fail3_44',
                                   'Temperature1_44', 'Temperature2_44', 'Temperature3_44', 'Unnamed_44', 'Time_45',
                                   'LD_V(mV)_45', 'LD_I(mA)_45', 'Pass/Fail1_45', 'Reverse_V(mV)_45', 'PD_P(mW)_45',
                                   'Pass/Fail3_45', 'Temperature1_45', 'Temperature2_45', 'Temperature3_45',
                                   'Unnamed_45', 'Time_46', 'LD_V(mV)_46', 'LD_I(mA)_46', 'Pass/Fail1_46',
                                   'Reverse_V(mV)_46', 'PD_P(mW)_46', 'Pass/Fail3_46', 'Temperature1_46',
                                   'Temperature2_46', 'Temperature3_46', 'Unnamed_46', 'Time_47', 'LD_V(mV)_47',
                                   'LD_I(mA)_47', 'Pass/Fail1_47', 'Reverse_V(mV)_47', 'PD_P(mW)_47', 'Pass/Fail3_47',
                                   'Temperature1_47', 'Temperature2_47', 'Temperature3_47', 'Unnamed_47', 'Time_48',
                                   'LD_V(mV)_48', 'LD_I(mA)_48', 'Pass/Fail1_48', 'Reverse_V(mV)_48', 'PD_P(mW)_48',
                                   'Pass/Fail3_48', 'Temperature1_48', 'Temperature2_48', 'Temperature3_48',
                                   'Unnamed_48', 'Time_49', 'LD_V(mV)_49', 'LD_I(mA)_49', 'Pass/Fail1_49',
                                   'Reverse_V(mV)_49', 'PD_P(mW)_49', 'Pass/Fail3_49', 'Temperature1_49',
                                   'Temperature2_49', 'Temperature3_49', 'Unnamed_49', 'Time_50', 'LD_V(mV)_50',
                                   'LD_I(mA)_50', 'Pass/Fail1_50', 'Reverse_V(mV)_50', 'PD_P(mW)_50', 'Pass/Fail3_50',
                                   'Temperature1_50', 'Temperature2_50', 'Temperature3_50', 'Unnamed_50', 'Time_51',
                                   'LD_V(mV)_51', 'LD_I(mA)_51', 'Pass/Fail1_51', 'Reverse_V(mV)_51', 'PD_P(mW)_51',
                                   'Pass/Fail3_51', 'Temperature1_51', 'Temperature2_51', 'Temperature3_51',
                                   'Unnamed_51', 'Time_52', 'LD_V(mV)_52', 'LD_I(mA)_52', 'Pass/Fail1_52',
                                   'Reverse_V(mV)_52', 'PD_P(mW)_52', 'Pass/Fail3_52', 'Temperature1_52',
                                   'Temperature2_52', 'Temperature3_52', 'Unnamed_52', 'Time_53', 'LD_V(mV)_53',
                                   'LD_I(mA)_53', 'Pass/Fail1_53', 'Reverse_V(mV)_53', 'PD_P(mW)_53', 'Pass/Fail3_53',
                                   'Temperature1_53', 'Temperature2_53', 'Temperature3_53', 'Unnamed_53', 'Time_54',
                                   'LD_V(mV)_54', 'LD_I(mA)_54', 'Pass/Fail1_54', 'Reverse_V(mV)_54', 'PD_P(mW)_54',
                                   'Pass/Fail3_54', 'Temperature1_54', 'Temperature2_54', 'Temperature3_54',
                                   'Unnamed_54', 'Time_55', 'LD_V(mV)_55', 'LD_I(mA)_55', 'Pass/Fail1_55',
                                   'Reverse_V(mV)_55', 'PD_P(mW)_55', 'Pass/Fail3_55', 'Temperature1_55',
                                   'Temperature2_55', 'Temperature3_55', 'Unnamed_55', 'Time_56', 'LD_V(mV)_56',
                                   'LD_I(mA)_56', 'Pass/Fail1_56', 'Reverse_V(mV)_56', 'PD_P(mW)_56', 'Pass/Fail3_56',
                                   'Temperature1_56', 'Temperature2_56', 'Temperature3_56', 'Unnamed_56', 'Time_57',
                                   'LD_V(mV)_57', 'LD_I(mA)_57', 'Pass/Fail1_57', 'Reverse_V(mV)_57', 'PD_P(mW)_57',
                                   'Pass/Fail3_57', 'Temperature1_57', 'Temperature2_57', 'Temperature3_57',
                                   'Unnamed_57', 'Time_58', 'LD_V(mV)_58', 'LD_I(mA)_58', 'Pass/Fail1_58',
                                   'Reverse_V(mV)_58', 'PD_P(mW)_58', 'Pass/Fail3_58', 'Temperature1_58',
                                   'Temperature2_58', 'Temperature3_58', 'Unnamed_58', 'Time_59', 'LD_V(mV)_59',
                                   'LD_I(mA)_59', 'Pass/Fail1_59', 'Reverse_V(mV)_59', 'PD_P(mW)_59', 'Pass/Fail3_59',
                                   'Temperature1_59', 'Temperature2_59', 'Temperature3_59', 'Unnamed_59', 'Time_60',
                                   'LD_V(mV)_60', 'LD_I(mA)_60', 'Pass/Fail1_60', 'Reverse_V(mV)_60', 'PD_P(mW)_60',
                                   'Pass/Fail3_60', 'Temperature1_60', 'Temperature2_60', 'Temperature3_60',
                                   'Unnamed_60', 'Time_61', 'LD_V(mV)_61', 'LD_I(mA)_61', 'Pass/Fail1_61',
                                   'Reverse_V(mV)_61', 'PD_P(mW)_61', 'Pass/Fail3_61', 'Temperature1_61',
                                   'Temperature2_61', 'Temperature3_61', 'Unnamed_61', 'Time_62', 'LD_V(mV)_62',
                                   'LD_I(mA)_62', 'Pass/Fail1_62', 'Reverse_V(mV)_62', 'PD_P(mW)_62', 'Pass/Fail3_62',
                                   'Temperature1_62', 'Temperature2_62', 'Temperature3_62', 'Unnamed_62', 'Time_63',
                                   'LD_V(mV)_63', 'LD_I(mA)_63', 'Pass/Fail1_63', 'Reverse_V(mV)_63', 'PD_P(mW)_63',
                                   'Pass/Fail3_63', 'Temperature1_63', 'Temperature2_63', 'Temperature3_63',
                                   'Unnamed_63', 'Time_64', 'LD_V(mV)_64', 'LD_I(mA)_64', 'Pass/Fail1_64',
                                   'Reverse_V(mV)_64', 'PD_P(mW)_64', 'Pass/Fail3_64', 'Temperature1_64',
                                   'Temperature2_64', 'Temperature3_64', 'Unnamed_64']

            elif data_hh.shape[1] > 800:
                data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'EA_V(mV)_1',
                                   'EA_I(mA)_1', 'Pass/Fail2_1', 'Reverse_V(mV)_1', 'PD_P(mW)_1', 'Pass/Fail3_1',
                                   'Temperature1_1', 'Temperature2_1', 'Temperature3_1', 'Unnamed_1', 'Time_2',
                                   'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'EA_V(mV)_2', 'EA_I(mA)_2',
                                   'Pass/Fail2_2', 'Reverse_V(mV)_2', 'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2',
                                   'Temperature2_2', 'Temperature3_2', 'Unnamed_2', 'Time_3', 'LD_V(mV)_3',
                                   'LD_I(mA)_3', 'Pass/Fail1_3', 'EA_V(mV)_3', 'EA_I(mA)_3', 'Pass/Fail2_3',
                                   'Reverse_V(mV)_3', 'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3',
                                   'Temperature3_3', 'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4',
                                   'EA_V(mV)_4', 'EA_I(mA)_4', 'Pass/Fail2_4', 'Reverse_V(mV)_4', 'PD_P(mW)_4',
                                   'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4', 'Unnamed_4',
                                   'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'EA_V(mV)_5', 'EA_I(mA)_5',
                                   'Pass/Fail2_5', 'Reverse_V(mV)_5', 'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5',
                                   'Temperature2_5', 'Temperature3_5', 'Unnamed_5', 'Time_6', 'LD_V(mV)_6',
                                   'LD_I(mA)_6', 'Pass/Fail1_6', 'EA_V(mV)_6', 'EA_I(mA)_6', 'Pass/Fail2_6',
                                   'Reverse_V(mV)_6', 'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6',
                                   'Temperature3_6', 'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7',
                                   'EA_V(mV)_7', 'EA_I(mA)_7', 'Pass/Fail2_7', 'Reverse_V(mV)_7', 'PD_P(mW)_7',
                                   'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7', 'Unnamed_7',
                                   'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'EA_V(mV)_8', 'EA_I(mA)_8',
                                   'Pass/Fail2_8', 'Reverse_V(mV)_8', 'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8',
                                   'Temperature2_8', 'Temperature3_8', 'Unnamed_8', 'Time_9', 'LD_V(mV)_9',
                                   'LD_I(mA)_9', 'Pass/Fail1_9', 'EA_V(mV)_9', 'EA_I(mA)_9', 'Pass/Fail2_9',
                                   'Reverse_V(mV)_9', 'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9',
                                   'Temperature3_9', 'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10',
                                   'Pass/Fail1_10', 'EA_V(mV)_10', 'EA_I(mA)_10', 'Pass/Fail2_10', 'Reverse_V(mV)_10',
                                   'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10', 'Temperature2_10',
                                   'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11', 'LD_I(mA)_11',
                                   'Pass/Fail1_11', 'EA_V(mV)_11', 'EA_I(mA)_11', 'Pass/Fail2_11', 'Reverse_V(mV)_11',
                                   'PD_P(mW)_11', 'Pass/Fail3_11', 'Temperature1_11', 'Temperature2_11',
                                   'Temperature3_11', 'Unnamed_11', 'Time_12', 'LD_V(mV)_12', 'LD_I(mA)_12',
                                   'Pass/Fail1_12', 'EA_V(mV)_12', 'EA_I(mA)_12', 'Pass/Fail2_12', 'Reverse_V(mV)_12',
                                   'PD_P(mW)_12', 'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12',
                                   'Temperature3_12', 'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13',
                                   'Pass/Fail1_13', 'EA_V(mV)_13', 'EA_I(mA)_13', 'Pass/Fail2_13', 'Reverse_V(mV)_13',
                                   'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13', 'Temperature2_13',
                                   'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14', 'LD_I(mA)_14',
                                   'Pass/Fail1_14', 'EA_V(mV)_14', 'EA_I(mA)_14', 'Pass/Fail2_14', 'Reverse_V(mV)_14',
                                   'PD_P(mW)_14', 'Pass/Fail3_14', 'Temperature1_14', 'Temperature2_14',
                                   'Temperature3_14', 'Unnamed_14', 'Time_15', 'LD_V(mV)_15', 'LD_I(mA)_15',
                                   'Pass/Fail1_15', 'EA_V(mV)_15', 'EA_I(mA)_15', 'Pass/Fail2_15', 'Reverse_V(mV)_15',
                                   'PD_P(mW)_15', 'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15',
                                   'Temperature3_15', 'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16',
                                   'Pass/Fail1_16', 'EA_V(mV)_16', 'EA_I(mA)_16', 'Pass/Fail2_16', 'Reverse_V(mV)_16',
                                   'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16', 'Temperature2_16',
                                   'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17', 'LD_I(mA)_17',
                                   'Pass/Fail1_17', 'EA_V(mV)_17', 'EA_I(mA)_17', 'Pass/Fail2_17', 'Reverse_V(mV)_17',
                                   'PD_P(mW)_17', 'Pass/Fail3_17', 'Temperature1_17', 'Temperature2_17',
                                   'Temperature3_17', 'Unnamed_17', 'Time_18', 'LD_V(mV)_18', 'LD_I(mA)_18',
                                   'Pass/Fail1_18', 'EA_V(mV)_18', 'EA_I(mA)_18', 'Pass/Fail2_18', 'Reverse_V(mV)_18',
                                   'PD_P(mW)_18', 'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18',
                                   'Temperature3_18', 'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19',
                                   'Pass/Fail1_19', 'EA_V(mV)_19', 'EA_I(mA)_19', 'Pass/Fail2_19', 'Reverse_V(mV)_19',
                                   'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19', 'Temperature2_19',
                                   'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20', 'LD_I(mA)_20',
                                   'Pass/Fail1_20', 'EA_V(mV)_20', 'EA_I(mA)_20', 'Pass/Fail2_20', 'Reverse_V(mV)_20',
                                   'PD_P(mW)_20', 'Pass/Fail3_20', 'Temperature1_20', 'Temperature2_20',
                                   'Temperature3_20', 'Unnamed_20', 'Time_21', 'LD_V(mV)_21', 'LD_I(mA)_21',
                                   'Pass/Fail1_21', 'EA_V(mV)_21', 'EA_I(mA)_21', 'Pass/Fail2_21', 'Reverse_V(mV)_21',
                                   'PD_P(mW)_21', 'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21',
                                   'Temperature3_21', 'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22',
                                   'Pass/Fail1_22', 'EA_V(mV)_22', 'EA_I(mA)_22', 'Pass/Fail2_22', 'Reverse_V(mV)_22',
                                   'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22', 'Temperature2_22',
                                   'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23', 'LD_I(mA)_23',
                                   'Pass/Fail1_23', 'EA_V(mV)_23', 'EA_I(mA)_23', 'Pass/Fail2_23', 'Reverse_V(mV)_23',
                                   'PD_P(mW)_23', 'Pass/Fail3_23', 'Temperature1_23', 'Temperature2_23',
                                   'Temperature3_23', 'Unnamed_23', 'Time_24', 'LD_V(mV)_24', 'LD_I(mA)_24',
                                   'Pass/Fail1_24', 'EA_V(mV)_24', 'EA_I(mA)_24', 'Pass/Fail2_24', 'Reverse_V(mV)_24',
                                   'PD_P(mW)_24', 'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24',
                                   'Temperature3_24', 'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25',
                                   'Pass/Fail1_25', 'EA_V(mV)_25', 'EA_I(mA)_25', 'Pass/Fail2_25', 'Reverse_V(mV)_25',
                                   'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25', 'Temperature2_25',
                                   'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26', 'LD_I(mA)_26',
                                   'Pass/Fail1_26', 'EA_V(mV)_26', 'EA_I(mA)_26', 'Pass/Fail2_26', 'Reverse_V(mV)_26',
                                   'PD_P(mW)_26', 'Pass/Fail3_26', 'Temperature1_26', 'Temperature2_26',
                                   'Temperature3_26', 'Unnamed_26', 'Time_27', 'LD_V(mV)_27', 'LD_I(mA)_27',
                                   'Pass/Fail1_27', 'EA_V(mV)_27', 'EA_I(mA)_27', 'Pass/Fail2_27', 'Reverse_V(mV)_27',
                                   'PD_P(mW)_27', 'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27',
                                   'Temperature3_27', 'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28',
                                   'Pass/Fail1_28', 'EA_V(mV)_28', 'EA_I(mA)_28', 'Pass/Fail2_28', 'Reverse_V(mV)_28',
                                   'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28', 'Temperature2_28',
                                   'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29', 'LD_I(mA)_29',
                                   'Pass/Fail1_29', 'EA_V(mV)_29', 'EA_I(mA)_29', 'Pass/Fail2_29', 'Reverse_V(mV)_29',
                                   'PD_P(mW)_29', 'Pass/Fail3_29', 'Temperature1_29', 'Temperature2_29',
                                   'Temperature3_29', 'Unnamed_29', 'Time_30', 'LD_V(mV)_30', 'LD_I(mA)_30',
                                   'Pass/Fail1_30', 'EA_V(mV)_30', 'EA_I(mA)_30', 'Pass/Fail2_30', 'Reverse_V(mV)_30',
                                   'PD_P(mW)_30', 'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30',
                                   'Temperature3_30', 'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31',
                                   'Pass/Fail1_31', 'EA_V(mV)_31', 'EA_I(mA)_31', 'Pass/Fail2_31', 'Reverse_V(mV)_31',
                                   'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31', 'Temperature2_31',
                                   'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32', 'LD_I(mA)_32',
                                   'Pass/Fail1_32', 'EA_V(mV)_32', 'EA_I(mA)_32', 'Pass/Fail2_32', 'Reverse_V(mV)_32',
                                   'PD_P(mW)_32', 'Pass/Fail3_32', 'Temperature1_32', 'Temperature2_32',
                                   'Temperature3_32', 'Unnamed_32', 'Time_33', 'LD_V(mV)_33', 'LD_I(mA)_33',
                                   'Pass/Fail1_33', 'EA_V(mV)_33', 'EA_I(mA)_33', 'Pass/Fail2_33', 'Reverse_V(mV)_33',
                                   'PD_P(mW)_33', 'Pass/Fail3_33', 'Temperature1_33', 'Temperature2_33',
                                   'Temperature3_33', 'Unnamed_33', 'Time_34', 'LD_V(mV)_34', 'LD_I(mA)_34',
                                   'Pass/Fail1_34', 'EA_V(mV)_34', 'EA_I(mA)_34', 'Pass/Fail2_34', 'Reverse_V(mV)_34',
                                   'PD_P(mW)_34', 'Pass/Fail3_34', 'Temperature1_34', 'Temperature2_34',
                                   'Temperature3_34', 'Unnamed_34', 'Time_35', 'LD_V(mV)_35', 'LD_I(mA)_35',
                                   'Pass/Fail1_35', 'EA_V(mV)_35', 'EA_I(mA)_35', 'Pass/Fail2_35', 'Reverse_V(mV)_35',
                                   'PD_P(mW)_35', 'Pass/Fail3_35', 'Temperature1_35', 'Temperature2_35',
                                   'Temperature3_35', 'Unnamed_35', 'Time_36', 'LD_V(mV)_36', 'LD_I(mA)_36',
                                   'Pass/Fail1_36', 'EA_V(mV)_36', 'EA_I(mA)_36', 'Pass/Fail2_36', 'Reverse_V(mV)_36',
                                   'PD_P(mW)_36', 'Pass/Fail3_36', 'Temperature1_36', 'Temperature2_36',
                                   'Temperature3_36', 'Unnamed_36', 'Time_37', 'LD_V(mV)_37', 'LD_I(mA)_37',
                                   'Pass/Fail1_37', 'EA_V(mV)_37', 'EA_I(mA)_37', 'Pass/Fail2_37', 'Reverse_V(mV)_37',
                                   'PD_P(mW)_37', 'Pass/Fail3_37', 'Temperature1_37', 'Temperature2_37',
                                   'Temperature3_37', 'Unnamed_37', 'Time_38', 'LD_V(mV)_38', 'LD_I(mA)_38',
                                   'Pass/Fail1_38', 'EA_V(mV)_38', 'EA_I(mA)_38', 'Pass/Fail2_38', 'Reverse_V(mV)_38',
                                   'PD_P(mW)_38', 'Pass/Fail3_38', 'Temperature1_38', 'Temperature2_38',
                                   'Temperature3_38', 'Unnamed_38', 'Time_39', 'LD_V(mV)_39', 'LD_I(mA)_39',
                                   'Pass/Fail1_39', 'EA_V(mV)_39', 'EA_I(mA)_39', 'Pass/Fail2_39', 'Reverse_V(mV)_39',
                                   'PD_P(mW)_39', 'Pass/Fail3_39', 'Temperature1_39', 'Temperature2_39',
                                   'Temperature3_39', 'Unnamed_39', 'Time_40', 'LD_V(mV)_40', 'LD_I(mA)_40',
                                   'Pass/Fail1_40', 'EA_V(mV)_40', 'EA_I(mA)_40', 'Pass/Fail2_40', 'Reverse_V(mV)_40',
                                   'PD_P(mW)_40', 'Pass/Fail3_40', 'Temperature1_40', 'Temperature2_40',
                                   'Temperature3_40', 'Unnamed_40', 'Time_41', 'LD_V(mV)_41', 'LD_I(mA)_41',
                                   'Pass/Fail1_41', 'EA_V(mV)_41', 'EA_I(mA)_41', 'Pass/Fail2_41', 'Reverse_V(mV)_41',
                                   'PD_P(mW)_41', 'Pass/Fail3_41', 'Temperature1_41', 'Temperature2_41',
                                   'Temperature3_41', 'Unnamed_41', 'Time_42', 'LD_V(mV)_42', 'LD_I(mA)_42',
                                   'Pass/Fail1_42', 'EA_V(mV)_42', 'EA_I(mA)_42', 'Pass/Fail2_42', 'Reverse_V(mV)_42',
                                   'PD_P(mW)_42', 'Pass/Fail3_42', 'Temperature1_42', 'Temperature2_42',
                                   'Temperature3_42', 'Unnamed_42', 'Time_43', 'LD_V(mV)_43', 'LD_I(mA)_43',
                                   'Pass/Fail1_43', 'EA_V(mV)_43', 'EA_I(mA)_43', 'Pass/Fail2_43', 'Reverse_V(mV)_43',
                                   'PD_P(mW)_43', 'Pass/Fail3_43', 'Temperature1_43', 'Temperature2_43',
                                   'Temperature3_43', 'Unnamed_43', 'Time_44', 'LD_V(mV)_44', 'LD_I(mA)_44',
                                   'Pass/Fail1_44', 'EA_V(mV)_44', 'EA_I(mA)_44', 'Pass/Fail2_44', 'Reverse_V(mV)_44',
                                   'PD_P(mW)_44', 'Pass/Fail3_44', 'Temperature1_44', 'Temperature2_44',
                                   'Temperature3_44', 'Unnamed_44', 'Time_45', 'LD_V(mV)_45', 'LD_I(mA)_45',
                                   'Pass/Fail1_45', 'EA_V(mV)_45', 'EA_I(mA)_45', 'Pass/Fail2_45', 'Reverse_V(mV)_45',
                                   'PD_P(mW)_45', 'Pass/Fail3_45', 'Temperature1_45', 'Temperature2_45',
                                   'Temperature3_45', 'Unnamed_45', 'Time_46', 'LD_V(mV)_46', 'LD_I(mA)_46',
                                   'Pass/Fail1_46', 'EA_V(mV)_46', 'EA_I(mA)_46', 'Pass/Fail2_46', 'Reverse_V(mV)_46',
                                   'PD_P(mW)_46', 'Pass/Fail3_46', 'Temperature1_46', 'Temperature2_46',
                                   'Temperature3_46', 'Unnamed_46', 'Time_47', 'LD_V(mV)_47', 'LD_I(mA)_47',
                                   'Pass/Fail1_47', 'EA_V(mV)_47', 'EA_I(mA)_47', 'Pass/Fail2_47', 'Reverse_V(mV)_47',
                                   'PD_P(mW)_47', 'Pass/Fail3_47', 'Temperature1_47', 'Temperature2_47',
                                   'Temperature3_47', 'Unnamed_47', 'Time_48', 'LD_V(mV)_48', 'LD_I(mA)_48',
                                   'Pass/Fail1_48', 'EA_V(mV)_48', 'EA_I(mA)_48', 'Pass/Fail2_48', 'Reverse_V(mV)_48',
                                   'PD_P(mW)_48', 'Pass/Fail3_48', 'Temperature1_48', 'Temperature2_48',
                                   'Temperature3_48', 'Unnamed_48', 'Time_49', 'LD_V(mV)_49', 'LD_I(mA)_49',
                                   'Pass/Fail1_49', 'EA_V(mV)_49', 'EA_I(mA)_49', 'Pass/Fail2_49', 'Reverse_V(mV)_49',
                                   'PD_P(mW)_49', 'Pass/Fail3_49', 'Temperature1_49', 'Temperature2_49',
                                   'Temperature3_49', 'Unnamed_49', 'Time_50', 'LD_V(mV)_50', 'LD_I(mA)_50',
                                   'Pass/Fail1_50', 'EA_V(mV)_50', 'EA_I(mA)_50', 'Pass/Fail2_50', 'Reverse_V(mV)_50',
                                   'PD_P(mW)_50', 'Pass/Fail3_50', 'Temperature1_50', 'Temperature2_50',
                                   'Temperature3_50', 'Unnamed_50', 'Time_51', 'LD_V(mV)_51', 'LD_I(mA)_51',
                                   'Pass/Fail1_51', 'EA_V(mV)_51', 'EA_I(mA)_51', 'Pass/Fail2_51', 'Reverse_V(mV)_51',
                                   'PD_P(mW)_51', 'Pass/Fail3_51', 'Temperature1_51', 'Temperature2_51',
                                   'Temperature3_51', 'Unnamed_51', 'Time_52', 'LD_V(mV)_52', 'LD_I(mA)_52',
                                   'Pass/Fail1_52', 'EA_V(mV)_52', 'EA_I(mA)_52', 'Pass/Fail2_52', 'Reverse_V(mV)_52',
                                   'PD_P(mW)_52', 'Pass/Fail3_52', 'Temperature1_52', 'Temperature2_52',
                                   'Temperature3_52', 'Unnamed_52', 'Time_53', 'LD_V(mV)_53', 'LD_I(mA)_53',
                                   'Pass/Fail1_53', 'EA_V(mV)_53', 'EA_I(mA)_53', 'Pass/Fail2_53', 'Reverse_V(mV)_53',
                                   'PD_P(mW)_53', 'Pass/Fail3_53', 'Temperature1_53', 'Temperature2_53',
                                   'Temperature3_53', 'Unnamed_53', 'Time_54', 'LD_V(mV)_54', 'LD_I(mA)_54',
                                   'Pass/Fail1_54', 'EA_V(mV)_54', 'EA_I(mA)_54', 'Pass/Fail2_54', 'Reverse_V(mV)_54',
                                   'PD_P(mW)_54', 'Pass/Fail3_54', 'Temperature1_54', 'Temperature2_54',
                                   'Temperature3_54', 'Unnamed_54', 'Time_55', 'LD_V(mV)_55', 'LD_I(mA)_55',
                                   'Pass/Fail1_55', 'EA_V(mV)_55', 'EA_I(mA)_55', 'Pass/Fail2_55', 'Reverse_V(mV)_55',
                                   'PD_P(mW)_55', 'Pass/Fail3_55', 'Temperature1_55', 'Temperature2_55',
                                   'Temperature3_55', 'Unnamed_55', 'Time_56', 'LD_V(mV)_56', 'LD_I(mA)_56',
                                   'Pass/Fail1_56', 'EA_V(mV)_56', 'EA_I(mA)_56', 'Pass/Fail2_56', 'Reverse_V(mV)_56',
                                   'PD_P(mW)_56', 'Pass/Fail3_56', 'Temperature1_56', 'Temperature2_56',
                                   'Temperature3_56', 'Unnamed_56', 'Time_57', 'LD_V(mV)_57', 'LD_I(mA)_57',
                                   'Pass/Fail1_57', 'EA_V(mV)_57', 'EA_I(mA)_57', 'Pass/Fail2_57', 'Reverse_V(mV)_57',
                                   'PD_P(mW)_57', 'Pass/Fail3_57', 'Temperature1_57', 'Temperature2_57',
                                   'Temperature3_57', 'Unnamed_57', 'Time_58', 'LD_V(mV)_58', 'LD_I(mA)_58',
                                   'Pass/Fail1_58', 'EA_V(mV)_58', 'EA_I(mA)_58', 'Pass/Fail2_58', 'Reverse_V(mV)_58',
                                   'PD_P(mW)_58', 'Pass/Fail3_58', 'Temperature1_58', 'Temperature2_58',
                                   'Temperature3_58', 'Unnamed_58', 'Time_59', 'LD_V(mV)_59', 'LD_I(mA)_59',
                                   'Pass/Fail1_59', 'EA_V(mV)_59', 'EA_I(mA)_59', 'Pass/Fail2_59', 'Reverse_V(mV)_59',
                                   'PD_P(mW)_59', 'Pass/Fail3_59', 'Temperature1_59', 'Temperature2_59',
                                   'Temperature3_59', 'Unnamed_59', 'Time_60', 'LD_V(mV)_60', 'LD_I(mA)_60',
                                   'Pass/Fail1_60', 'EA_V(mV)_60', 'EA_I(mA)_60', 'Pass/Fail2_60', 'Reverse_V(mV)_60',
                                   'PD_P(mW)_60', 'Pass/Fail3_60', 'Temperature1_60', 'Temperature2_60',
                                   'Temperature3_60', 'Unnamed_60', 'Time_61', 'LD_V(mV)_61', 'LD_I(mA)_61',
                                   'Pass/Fail1_61', 'EA_V(mV)_61', 'EA_I(mA)_61', 'Pass/Fail2_61', 'Reverse_V(mV)_61',
                                   'PD_P(mW)_61', 'Pass/Fail3_61', 'Temperature1_61', 'Temperature2_61',
                                   'Temperature3_61', 'Unnamed_61', 'Time_62', 'LD_V(mV)_62', 'LD_I(mA)_62',
                                   'Pass/Fail1_62', 'EA_V(mV)_62', 'EA_I(mA)_62', 'Pass/Fail2_62', 'Reverse_V(mV)_62',
                                   'PD_P(mW)_62', 'Pass/Fail3_62', 'Temperature1_62', 'Temperature2_62',
                                   'Temperature3_62', 'Unnamed_62', 'Time_63', 'LD_V(mV)_63', 'LD_I(mA)_63',
                                   'Pass/Fail1_63', 'EA_V(mV)_63', 'EA_I(mA)_63', 'Pass/Fail2_63', 'Reverse_V(mV)_63',
                                   'PD_P(mW)_63', 'Pass/Fail3_63', 'Temperature1_63', 'Temperature2_63',
                                   'Temperature3_63', 'Unnamed_63', 'Time_64', 'LD_V(mV)_64', 'LD_I(mA)_64',
                                   'Pass/Fail1_64', 'EA_V(mV)_64', 'EA_I(mA)_64', 'Pass/Fail2_64', 'Reverse_V(mV)_64',
                                   'PD_P(mW)_64', 'Pass/Fail3_64', 'Temperature1_64', 'Temperature2_64',
                                   'Temperature3_64', 'Unnamed_64']
            else:
                data_hh.columns = ['Index', 'Time_1', 'LD_V(mV)_1', 'LD_I(mA)_1', 'Pass/Fail1_1', 'Reverse_V(mV)_1',
                                   'PD_P(mW)_1', 'Pass/Fail3_1', 'Temperature1_1', 'Temperature2_1', 'Temperature3_1',
                                   'Unnamed_1', 'Time_2', 'LD_V(mV)_2', 'LD_I(mA)_2', 'Pass/Fail1_2', 'Reverse_V(mV)_2',
                                   'PD_P(mW)_2', 'Pass/Fail3_2', 'Temperature1_2', 'Temperature2_2', 'Temperature3_2',
                                   'Unnamed_2', 'Time_3', 'LD_V(mV)_3', 'LD_I(mA)_3', 'Pass/Fail1_3', 'Reverse_V(mV)_3',
                                   'PD_P(mW)_3', 'Pass/Fail3_3', 'Temperature1_3', 'Temperature2_3', 'Temperature3_3',
                                   'Unnamed_3', 'Time_4', 'LD_V(mV)_4', 'LD_I(mA)_4', 'Pass/Fail1_4', 'Reverse_V(mV)_4',
                                   'PD_P(mW)_4', 'Pass/Fail3_4', 'Temperature1_4', 'Temperature2_4', 'Temperature3_4',
                                   'Unnamed_4', 'Time_5', 'LD_V(mV)_5', 'LD_I(mA)_5', 'Pass/Fail1_5', 'Reverse_V(mV)_5',
                                   'PD_P(mW)_5', 'Pass/Fail3_5', 'Temperature1_5', 'Temperature2_5', 'Temperature3_5',
                                   'Unnamed_5', 'Time_6', 'LD_V(mV)_6', 'LD_I(mA)_6', 'Pass/Fail1_6', 'Reverse_V(mV)_6',
                                   'PD_P(mW)_6', 'Pass/Fail3_6', 'Temperature1_6', 'Temperature2_6', 'Temperature3_6',
                                   'Unnamed_6', 'Time_7', 'LD_V(mV)_7', 'LD_I(mA)_7', 'Pass/Fail1_7', 'Reverse_V(mV)_7',
                                   'PD_P(mW)_7', 'Pass/Fail3_7', 'Temperature1_7', 'Temperature2_7', 'Temperature3_7',
                                   'Unnamed_7', 'Time_8', 'LD_V(mV)_8', 'LD_I(mA)_8', 'Pass/Fail1_8', 'Reverse_V(mV)_8',
                                   'PD_P(mW)_8', 'Pass/Fail3_8', 'Temperature1_8', 'Temperature2_8', 'Temperature3_8',
                                   'Unnamed_8', 'Time_9', 'LD_V(mV)_9', 'LD_I(mA)_9', 'Pass/Fail1_9', 'Reverse_V(mV)_9',
                                   'PD_P(mW)_9', 'Pass/Fail3_9', 'Temperature1_9', 'Temperature2_9', 'Temperature3_9',
                                   'Unnamed_9', 'Time_10', 'LD_V(mV)_10', 'LD_I(mA)_10', 'Pass/Fail1_10',
                                   'Reverse_V(mV)_10', 'PD_P(mW)_10', 'Pass/Fail3_10', 'Temperature1_10',
                                   'Temperature2_10', 'Temperature3_10', 'Unnamed_10', 'Time_11', 'LD_V(mV)_11',
                                   'LD_I(mA)_11', 'Pass/Fail1_11', 'Reverse_V(mV)_11', 'PD_P(mW)_11', 'Pass/Fail3_11',
                                   'Temperature1_11', 'Temperature2_11', 'Temperature3_11', 'Unnamed_11', 'Time_12',
                                   'LD_V(mV)_12', 'LD_I(mA)_12', 'Pass/Fail1_12', 'Reverse_V(mV)_12', 'PD_P(mW)_12',
                                   'Pass/Fail3_12', 'Temperature1_12', 'Temperature2_12', 'Temperature3_12',
                                   'Unnamed_12', 'Time_13', 'LD_V(mV)_13', 'LD_I(mA)_13', 'Pass/Fail1_13',
                                   'Reverse_V(mV)_13', 'PD_P(mW)_13', 'Pass/Fail3_13', 'Temperature1_13',
                                   'Temperature2_13', 'Temperature3_13', 'Unnamed_13', 'Time_14', 'LD_V(mV)_14',
                                   'LD_I(mA)_14', 'Pass/Fail1_14', 'Reverse_V(mV)_14', 'PD_P(mW)_14', 'Pass/Fail3_14',
                                   'Temperature1_14', 'Temperature2_14', 'Temperature3_14', 'Unnamed_14', 'Time_15',
                                   'LD_V(mV)_15', 'LD_I(mA)_15', 'Pass/Fail1_15', 'Reverse_V(mV)_15', 'PD_P(mW)_15',
                                   'Pass/Fail3_15', 'Temperature1_15', 'Temperature2_15', 'Temperature3_15',
                                   'Unnamed_15', 'Time_16', 'LD_V(mV)_16', 'LD_I(mA)_16', 'Pass/Fail1_16',
                                   'Reverse_V(mV)_16', 'PD_P(mW)_16', 'Pass/Fail3_16', 'Temperature1_16',
                                   'Temperature2_16', 'Temperature3_16', 'Unnamed_16', 'Time_17', 'LD_V(mV)_17',
                                   'LD_I(mA)_17', 'Pass/Fail1_17', 'Reverse_V(mV)_17', 'PD_P(mW)_17', 'Pass/Fail3_17',
                                   'Temperature1_17', 'Temperature2_17', 'Temperature3_17', 'Unnamed_17', 'Time_18',
                                   'LD_V(mV)_18', 'LD_I(mA)_18', 'Pass/Fail1_18', 'Reverse_V(mV)_18', 'PD_P(mW)_18',
                                   'Pass/Fail3_18', 'Temperature1_18', 'Temperature2_18', 'Temperature3_18',
                                   'Unnamed_18', 'Time_19', 'LD_V(mV)_19', 'LD_I(mA)_19', 'Pass/Fail1_19',
                                   'Reverse_V(mV)_19', 'PD_P(mW)_19', 'Pass/Fail3_19', 'Temperature1_19',
                                   'Temperature2_19', 'Temperature3_19', 'Unnamed_19', 'Time_20', 'LD_V(mV)_20',
                                   'LD_I(mA)_20', 'Pass/Fail1_20', 'Reverse_V(mV)_20', 'PD_P(mW)_20', 'Pass/Fail3_20',
                                   'Temperature1_20', 'Temperature2_20', 'Temperature3_20', 'Unnamed_20', 'Time_21',
                                   'LD_V(mV)_21', 'LD_I(mA)_21', 'Pass/Fail1_21', 'Reverse_V(mV)_21', 'PD_P(mW)_21',
                                   'Pass/Fail3_21', 'Temperature1_21', 'Temperature2_21', 'Temperature3_21',
                                   'Unnamed_21', 'Time_22', 'LD_V(mV)_22', 'LD_I(mA)_22', 'Pass/Fail1_22',
                                   'Reverse_V(mV)_22', 'PD_P(mW)_22', 'Pass/Fail3_22', 'Temperature1_22',
                                   'Temperature2_22', 'Temperature3_22', 'Unnamed_22', 'Time_23', 'LD_V(mV)_23',
                                   'LD_I(mA)_23', 'Pass/Fail1_23', 'Reverse_V(mV)_23', 'PD_P(mW)_23', 'Pass/Fail3_23',
                                   'Temperature1_23', 'Temperature2_23', 'Temperature3_23', 'Unnamed_23', 'Time_24',
                                   'LD_V(mV)_24', 'LD_I(mA)_24', 'Pass/Fail1_24', 'Reverse_V(mV)_24', 'PD_P(mW)_24',
                                   'Pass/Fail3_24', 'Temperature1_24', 'Temperature2_24', 'Temperature3_24',
                                   'Unnamed_24', 'Time_25', 'LD_V(mV)_25', 'LD_I(mA)_25', 'Pass/Fail1_25',
                                   'Reverse_V(mV)_25', 'PD_P(mW)_25', 'Pass/Fail3_25', 'Temperature1_25',
                                   'Temperature2_25', 'Temperature3_25', 'Unnamed_25', 'Time_26', 'LD_V(mV)_26',
                                   'LD_I(mA)_26', 'Pass/Fail1_26', 'Reverse_V(mV)_26', 'PD_P(mW)_26', 'Pass/Fail3_26',
                                   'Temperature1_26', 'Temperature2_26', 'Temperature3_26', 'Unnamed_26', 'Time_27',
                                   'LD_V(mV)_27', 'LD_I(mA)_27', 'Pass/Fail1_27', 'Reverse_V(mV)_27', 'PD_P(mW)_27',
                                   'Pass/Fail3_27', 'Temperature1_27', 'Temperature2_27', 'Temperature3_27',
                                   'Unnamed_27', 'Time_28', 'LD_V(mV)_28', 'LD_I(mA)_28', 'Pass/Fail1_28',
                                   'Reverse_V(mV)_28', 'PD_P(mW)_28', 'Pass/Fail3_28', 'Temperature1_28',
                                   'Temperature2_28', 'Temperature3_28', 'Unnamed_28', 'Time_29', 'LD_V(mV)_29',
                                   'LD_I(mA)_29', 'Pass/Fail1_29', 'Reverse_V(mV)_29', 'PD_P(mW)_29', 'Pass/Fail3_29',
                                   'Temperature1_29', 'Temperature2_29', 'Temperature3_29', 'Unnamed_29', 'Time_30',
                                   'LD_V(mV)_30', 'LD_I(mA)_30', 'Pass/Fail1_30', 'Reverse_V(mV)_30', 'PD_P(mW)_30',
                                   'Pass/Fail3_30', 'Temperature1_30', 'Temperature2_30', 'Temperature3_30',
                                   'Unnamed_30', 'Time_31', 'LD_V(mV)_31', 'LD_I(mA)_31', 'Pass/Fail1_31',
                                   'Reverse_V(mV)_31', 'PD_P(mW)_31', 'Pass/Fail3_31', 'Temperature1_31',
                                   'Temperature2_31', 'Temperature3_31', 'Unnamed_31', 'Time_32', 'LD_V(mV)_32',
                                   'LD_I(mA)_32', 'Pass/Fail1_32', 'Reverse_V(mV)_32', 'PD_P(mW)_32', 'Pass/Fail3_32',
                                   'Temperature1_32', 'Temperature2_32', 'Temperature3_32', 'Unnamed_32']

            list_BI_hour = []
            for i in range(1, 65):
                data_SN_i = data_hh[['Time_' + str(i), 'LD_V(mV)_' + str(i), 'LD_I(mA)_' + str(i), 'Pass/Fail1_' + str(i)]]
                data_SN_i.columns = ['Time', 'LD_V(mV)', 'LD_I(mA)', 'Pass/Fail1']
                BI_hour_i = len(data_SN_i[data_SN_i['Pass/Fail1'] == "Pass"])
                list_BI_hour.append(BI_hour_i)
            data_h = pd.DataFrame({"Position": list_POS, "BI_hour": list_BI_hour})


        for path_old in os.listdir(os.path.join(path2, path3)):
            data_old = pd.read_csv(os.path.join(path2, path3, path_old), on_bad_lines='skip', sep=',',lineterminator='\n')
            ROP = ROP1(data_old)
            data_all = data_old.merge(data_h, on="Position", how="left")

            if len(data_all[(data_all['Overall Failure Mode'] == 'ACC Fail') & (data_all['BI_hour'] == 0)])>0:
                data_sql = data_all[(data_all['Overall Failure Mode'] == 'ACC Fail') & (data_all['BI_hour'] == 0) & (data_all['Test Stage'] == ROP)]
                data_sql=data_sql[['WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID','Carrier ID','Fixture Position', 'Date','Time','PN', 'Recipe Name', 'Test Stage','LD Test Result', 'EA Test Result', 'Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode','BI_hour']]
                engine = create_engine('mssql+pymssql://TXadmin:TX%40admin2022@10.170.0.100/TXmydata')
                data_sql.to_sql('table_5', engine, if_exists='append', index=False)

                data_all.loc[(data_all['Overall Failure Mode'] == 'ACC Fail') & (data_all['BI_hour'] == 0), 'Overall Failure Mode'] = 'OPS LD Fail'
                data_all.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID','Carrier ID', 'BI System ID', 'Operator ID', 'Fixture Position', 'Date','Time', 'System Version', 'PN', 'Recipe Name', 'Test Stage','LD Test Result', 'EA Test Result', 'Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH','Iop', 'SE', 'Kink', 'Kink Current Point', 'P_max', 'P_mA', 'Vf_mA','Rs', 'DC ER(EA)', 'EA Current Slope', 'EA_I_V', 'Delta ITH','Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER', 'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I', 'Delta EA_V_I', 'DCER_Class', 'r', 'BI_hour']
                data_all = data_all.drop(['BI_hour','r'], axis=1)
                data_all['Position'] = data_all['Position'].map(dict_A00)
                data_all.to_csv(os.path.join(path2, path3, path_old), index=None, encoding='utf_8_sig')

                data_old=data_all

            data_old_ROP = data_old[(data_old['Test Stage'] == ROP)]
            data_old_ROP.insert(0, 'times', 0)
            data_old_ROP.insert(0, 'Result', data_old_ROP['Overall Failure Mode'])
            data_old_ROP['Result'].fillna("PASS", inplace=True)
            data_old_ROP = data_old_ROP[
                ['WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID', 'Fixture Position', 'Date',
                 'Time', 'PN', 'Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result', 'Overall Result',
                 'Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'times', 'Result']]

            try:
                max_date = data_old_ROP['Date'].max()
                data_old_ROP['Date'] = max_date
            except:
                1212

            if path_old[0:1] != 'R':
                engine = create_engine('mssql+pymssql://TXadmin:TX%40admin2022@10.170.0.100/TXmydata')
                data_old_ROP.to_sql('table_7', engine, if_exists='append', index=False)
            else:
                engine = create_engine('mssql+pymssql://TXadmin:TX%40admin2022@10.170.0.100/TXmydata')
                data_old_ROP.to_sql('table_8', engine, if_exists='append', index=False)

                try:
                    con = pymssql.connect('10.170.0.100', 'TXadmin', 'TX@admin2022', 'TXmydata', charset='utf8',autocommit=True)
                    cur = con.cursor()
                    for i in range(0,len(data_old_ROP)):
                        try:
                            a = cur.execute('update table_7 set Result = %s where SN = %s',(data_old_ROP['Result'].iloc[i],data_old_ROP['SN'].iloc[i]))
                            b = cur.execute('update table_7 set times = %s where SN = %s',(1,data_old_ROP['SN'].iloc[i]))
                        except Exception as e3:
                            logger.exception(data_old_ROP['SN'].iloc[i])
                            logger.exception(e3)
                    con.commit()
                except Exception as e2:
                    logger.exception(e2)
    except Exception as e1:
        logger.exception(path2)
        logger.exception(e1)
def copy_csv_rows(source_file,ACC,HH,HH2,list_step,ACC2,start_row,end_row):
    from datetime import datetime
    def process_time_column(time_str, delta):
        try:
            dt = datetime.strptime(time_str, '%Y/%m/%d_%H:%M:%S')
            new_dt = dt - timedelta(hours=int(delta))
            return new_dt.strftime('%Y/%m/%d_%H:%M:%S')
        except ValueError:
            return time_str
    try:
        for wjj in os.listdir(source_file):
            if wjj==ACC:
                for wj_ACC in os.listdir(os.path.join(source_file,wjj)):
                    source_file_ACC=os.path.join(source_file,wjj,wj_ACC)
                    with open(source_file_ACC,'r',newline='',encoding='utf-8') as f:
                        reader=csv.reader(f)
                        rows=list(reader)
                        start_row = start_row - 1  # 转换为0-based索引
                        end_row = end_row
                        original_block = [row.copy() for row in rows[start_row:end_row]]
                        processed_block = []
                        for row in rows[start_row:end_row]:
                            new_row = row.copy()
                            col_index = 1  # 第2列
                            while col_index < len(new_row):
                                new_row[col_index] = process_time_column(new_row[col_index],int(HH2)-int(HH))
                                col_index += 14  # 每隔14列处理一次
                            processed_block.append(new_row)
                        new_rows = rows[:start_row] + processed_block + original_block + rows[end_row:]
                        for i in range(7, len(new_rows)):  # 第8行是索引7
                            new_rows[i][0] = str(i - 6)  # 重新编号从1开始
                        with open(source_file_ACC,'w',newline='',encoding='utf-8') as csvfile:
                            writer = csv.writer(csvfile)
                            for row in new_rows:
                                writer.writerow(row)
                folder_path=os.path.join(source_file,wjj)
                folder_name = os.path.basename(folder_path)
                if ',' in folder_name:
                    new_name = ACC2 + folder_name[folder_name.find(','):]
                    parent_dir = os.path.dirname(folder_path)
                    new_path = os.path.join(parent_dir, new_name)
                    os.rename(folder_path, new_path)
                    # folder_path.set(new_path)
            if "DataProcessing" in wjj:
                for wj_dp in os.listdir(os.path.join(source_file,wjj)):
                    data_old = pd.read_csv(os.path.join(source_file,wjj,wj_dp), encoding='utf-8',engine='python')
                    for i in range(1, len(list_step)):
                        data_old.loc[(data_old['Test Stage'] == list_step[i]), 'Test Stage'] = list_step[i].replace(str(HH) + "hr", str(HH2) + "hr")
                    for j in range(len(data_old)):
                        if data_old['Test Stage'].iloc[j] == list_step[0]:
                            d = data_old['Date'].iloc[j]
                            t = data_old['Time'].iloc[j]
                            dt = str(d) + "_" + str(t)
                            dt_2 = process_time_column(dt,int(HH2)-int(HH))
                            dt_3 = dt_2.split("_")
                            data_old.loc[j, 'Date'] = dt_3[0]
                            data_old.loc[j, 'Time'] = dt_3[1]
                    try:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID','BI System ID', 'Operator ID', 'Fixture Position', 'Date', 'Time',
                                            'System Version', 'PN','Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result','Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink','Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs', 'DC ER(EA)','EA Current Slope','EA_I_V', 'Delta ITH', 'Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I','Delta EA_V_I', 'DCER_Class', 'r']
                        data_old = data_old.drop(['r'], axis=1)
                    except:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID','BI System ID', 'Operator ID', 'Fixture Position', 'Date', 'Time',
                                            'System Version', 'PN','Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result','Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink','Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs', 'DC ER(EA)','EA Current Slope','EA_I_V', 'Delta ITH', 'Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I','Delta EA_V_I', 'DCER_Class']
                    data_old['Position'] = data_old['Position'].map(dict_A00)
                    data_old.to_csv(os.path.join(source_file,wjj,wj_dp), index=None,encoding='utf_8_sig')
    except:
        time.sleep(120)
        for wjj in os.listdir(source_file):
            if wjj==ACC:
                for wj_ACC in os.listdir(os.path.join(source_file,wjj)):
                    source_file_ACC=os.path.join(source_file,wjj,wj_ACC)
                    with open(source_file_ACC,'r',newline='',encoding='utf-8') as f:
                        reader=csv.reader(f)
                        rows=list(reader)
                        start_row = start_row - 1  # 转换为0-based索引
                        end_row = end_row
                        original_block = [row.copy() for row in rows[start_row:end_row]]
                        processed_block = []
                        for row in rows[start_row:end_row]:
                            new_row = row.copy()
                            col_index = 1  # 第2列
                            while col_index < len(new_row):
                                new_row[col_index] = process_time_column(new_row[col_index],int(HH2)-int(HH))
                                col_index += 14  # 每隔14列处理一次
                            processed_block.append(new_row)
                        new_rows = rows[:start_row] + processed_block + original_block + rows[end_row:]
                        for i in range(7, len(new_rows)):  # 第8行是索引7
                            new_rows[i][0] = str(i - 6)  # 重新编号从1开始
                        with open(source_file_ACC,'w',newline='',encoding='utf-8') as csvfile:
                            writer = csv.writer(csvfile)
                            for row in new_rows:
                                writer.writerow(row)
                folder_path=os.path.join(source_file,wjj)
                folder_name = os.path.basename(folder_path)
                if ',' in folder_name:
                    new_name = ACC2 + folder_name[folder_name.find(','):]
                    parent_dir = os.path.dirname(folder_path)
                    new_path = os.path.join(parent_dir, new_name)
                    os.rename(folder_path, new_path)
                    # folder_path.set(new_path)
            if "DataProcessing" in wjj:
                for wj_dp in os.listdir(os.path.join(source_file,wjj)):
                    data_old = pd.read_csv(os.path.join(source_file,wjj,wj_dp), encoding='utf-8',engine='python')
                    for i in range(1, len(list_step)):
                        data_old.loc[(data_old['Test Stage'] == list_step[i]), 'Test Stage'] = list_step[i].replace(str(HH) + "hr", str(HH2) + "hr")
                    for j in range(len(data_old)):
                        if data_old['Test Stage'].iloc[j] == list_step[0]:
                            d = data_old['Date'].iloc[j]
                            t = data_old['Time'].iloc[j]
                            dt = str(d) + "_" + str(t)
                            dt_2 = process_time_column(dt,int(HH2)-int(HH))
                            dt_3 = dt_2.split("_")
                            data_old.loc[j, 'Date'] = dt_3[0]
                            data_old.loc[j, 'Time'] = dt_3[1]
                    try:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID','BI System ID', 'Operator ID', 'Fixture Position', 'Date', 'Time',
                                            'System Version', 'PN','Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result','Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink','Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs', 'DC ER(EA)','EA Current Slope','EA_I_V', 'Delta ITH', 'Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I','Delta EA_V_I', 'DCER_Class', 'r']
                        data_old = data_old.drop(['r'], axis=1)
                    except:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID','BI System ID', 'Operator ID', 'Fixture Position', 'Date', 'Time',
                                            'System Version', 'PN','Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result','Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink','Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs', 'DC ER(EA)','EA Current Slope','EA_I_V', 'Delta ITH', 'Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I','Delta EA_V_I', 'DCER_Class']
                    data_old['Position'] = data_old['Position'].map(dict_A00)
                    data_old.to_csv(os.path.join(source_file,wjj,wj_dp), index=None,encoding='utf_8_sig')


def copy_csv_rows_LUM(source_file, ACC, HH, HH2, list_step, ACC2, start_row, end_row):
    from datetime import datetime
    def process_time_column(time_str, delta):
        try:
            dt = datetime.strptime(time_str, '%Y/%m/%d_%H:%M:%S')
            new_dt = dt - timedelta(hours=int(delta))
            # new_dt = dt - timedelta(hours=int(delta)/2)
            return new_dt.strftime('%Y/%m/%d_%H:%M:%S')
        except ValueError:
            return time_str

    def process_time_column_1(time_str, delta_H, delta_M):
        try:
            dt = datetime.strptime(time_str, '%Y/%m/%d_%H:%M:%S')
            new_dt = dt - timedelta(hours=int(delta_H), minutes=int(delta_M))
            # new_dt = dt - timedelta(hours=int(delta)/2)
            return new_dt.strftime('%Y/%m/%d_%H:%M:%S')
        except ValueError:
            return time_str

    try:
        for wjj in os.listdir(source_file):
            if wjj == ACC:
                for wj_ACC in os.listdir(os.path.join(source_file, wjj)):
                    source_file_ACC = os.path.join(source_file, wjj, wj_ACC)
                    with open(source_file_ACC, 'r', newline='', encoding='utf-8') as f:
                        reader = csv.reader(f)
                        rows = list(reader)

                        start_row = start_row - 1  # 转换为0-based索引
                        end_row = end_row

                        ii = 9
                        for row in rows[start_row:end_row]:
                            col_index = 1  # 第2列
                            while col_index < len(row):
                                row[col_index] = process_time_column_1(row[col_index], ii, -ii)
                                col_index += 14  # 每隔14列处理一次
                            ii = ii - 1

                        original_block = [row.copy() for row in rows[start_row:end_row]]
                        processed_block = []
                        for row in rows[start_row:end_row]:
                            new_row = row.copy()
                            col_index = 1  # 第2列
                            while col_index < len(new_row):
                                new_row[col_index] = process_time_column(new_row[col_index], int(HH2) - int(HH))
                                col_index += 14  # 每隔14列处理一次
                            processed_block.append(new_row)

                        new_rows = rows[:start_row] + processed_block + original_block + rows[end_row:]
                        for i in range(7, len(new_rows)):  # 第8行是索引7
                            new_rows[i][0] = str(i - 6)  # 重新编号从1开始
                        with open(source_file_ACC, 'w', newline='', encoding='utf-8') as csvfile:
                            writer = csv.writer(csvfile)
                            for row in new_rows:
                                writer.writerow(row)
                folder_path = os.path.join(source_file, wjj)
                folder_name = os.path.basename(folder_path)
                if ',' in folder_name:
                    new_name = ACC2 + folder_name[folder_name.find(','):]
                    parent_dir = os.path.dirname(folder_path)
                    new_path = os.path.join(parent_dir, new_name)
                    os.rename(folder_path, new_path)
                    # folder_path.set(new_path)
            if "DataProcessing" in wjj:
                for wj_dp in os.listdir(os.path.join(source_file, wjj)):
                    data_old = pd.read_csv(os.path.join(source_file, wjj, wj_dp), encoding='utf-8', engine='python')
                    for i in range(1, len(list_step)):
                        data_old.loc[(data_old['Test Stage'] == list_step[i]), 'Test Stage'] = list_step[i].replace(
                            str(0) + "hr", str(HH2) + "hr")
                    for j in range(len(data_old)):
                        if data_old['Test Stage'].iloc[j] == list_step[0]:
                            d = data_old['Date'].iloc[j]
                            t = data_old['Time'].iloc[j]
                            dt = str(d) + "_" + str(t)
                            dt_2 = process_time_column(dt, int(HH2))
                            dt_3 = dt_2.split("_")
                            data_old.loc[j, 'Date'] = dt_3[0]
                            data_old.loc[j, 'Time'] = dt_3[1]
                    try:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID',
                                            'Carrier ID', 'BI System ID', 'Operator ID', 'Fixture Position', 'Date',
                                            'Time',
                                            'System Version', 'PN', 'Recipe Name', 'Test Stage', 'LD Test Result',
                                            'EA Test Result', 'Overall Result', 'Overall Failure Mode',
                                            'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink', 'Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs',
                                            'DC ER(EA)', 'EA Current Slope', 'EA_I_V', 'Delta ITH', 'Delta Iop',
                                            'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V', 'Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH',
                                            'Recipe PN', 'Delta Vf', 'EA_V_I', 'Delta EA_V_I', 'DCER_Class', 'r']
                        data_old = data_old.drop(['r'], axis=1)
                    except:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID',
                                            'Carrier ID', 'BI System ID', 'Operator ID', 'Fixture Position', 'Date',
                                            'Time',
                                            'System Version', 'PN', 'Recipe Name', 'Test Stage', 'LD Test Result',
                                            'EA Test Result', 'Overall Result', 'Overall Failure Mode',
                                            'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink', 'Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs',
                                            'DC ER(EA)', 'EA Current Slope', 'EA_I_V', 'Delta ITH', 'Delta Iop',
                                            'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V', 'Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH',
                                            'Recipe PN', 'Delta Vf', 'EA_V_I', 'Delta EA_V_I', 'DCER_Class']
                    data_old['Position'] = data_old['Position'].map(dict_A00)
                    data_old.to_csv(os.path.join(source_file, wjj, wj_dp), index=None, encoding='utf_8_sig')
    except:
        time.sleep(120)
        for wjj in os.listdir(source_file):
            if wjj == ACC:
                for wj_ACC in os.listdir(os.path.join(source_file, wjj)):
                    source_file_ACC = os.path.join(source_file, wjj, wj_ACC)
                    with open(source_file_ACC, 'r', newline='', encoding='utf-8') as f:
                        reader = csv.reader(f)
                        rows = list(reader)

                        start_row = start_row - 1  # 转换为0-based索引
                        end_row = end_row

                        ii = 9
                        for row in rows[start_row:end_row]:
                            col_index = 1  # 第2列
                            while col_index < len(row):
                                row[col_index] = process_time_column_1(row[col_index], ii, -ii)
                                col_index += 14  # 每隔14列处理一次
                            ii = ii - 1

                        original_block = [row.copy() for row in rows[start_row:end_row]]
                        processed_block = []
                        for row in rows[start_row:end_row]:
                            new_row = row.copy()
                            col_index = 1  # 第2列
                            while col_index < len(new_row):
                                new_row[col_index] = process_time_column(new_row[col_index], int(HH2) - int(HH))
                                col_index += 14  # 每隔14列处理一次
                            processed_block.append(new_row)

                        new_rows = rows[:start_row] + processed_block + original_block + rows[end_row:]
                        for i in range(7, len(new_rows)):  # 第8行是索引7
                            new_rows[i][0] = str(i - 6)  # 重新编号从1开始
                        with open(source_file_ACC, 'w', newline='', encoding='utf-8') as csvfile:
                            writer = csv.writer(csvfile)
                            for row in new_rows:
                                writer.writerow(row)
                folder_path = os.path.join(source_file, wjj)
                folder_name = os.path.basename(folder_path)
                if ',' in folder_name:
                    new_name = ACC2 + folder_name[folder_name.find(','):]
                    parent_dir = os.path.dirname(folder_path)
                    new_path = os.path.join(parent_dir, new_name)
                    os.rename(folder_path, new_path)
                    # folder_path.set(new_path)
            if "DataProcessing" in wjj:
                for wj_dp in os.listdir(os.path.join(source_file, wjj)):
                    data_old = pd.read_csv(os.path.join(source_file, wjj, wj_dp), encoding='utf-8', engine='python')
                    for i in range(1, len(list_step)):
                        data_old.loc[(data_old['Test Stage'] == list_step[i]), 'Test Stage'] = list_step[i].replace(
                            str(0) + "hr", str(HH2) + "hr")
                    for j in range(len(data_old)):
                        if data_old['Test Stage'].iloc[j] == list_step[0]:
                            d = data_old['Date'].iloc[j]
                            t = data_old['Time'].iloc[j]
                            dt = str(d) + "_" + str(t)
                            dt_2 = process_time_column(dt, int(HH2))
                            dt_3 = dt_2.split("_")
                            data_old.loc[j, 'Date'] = dt_3[0]
                            data_old.loc[j, 'Time'] = dt_3[1]
                    try:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID',
                                            'Carrier ID', 'BI System ID', 'Operator ID', 'Fixture Position', 'Date',
                                            'Time',
                                            'System Version', 'PN', 'Recipe Name', 'Test Stage', 'LD Test Result',
                                            'EA Test Result', 'Overall Result', 'Overall Failure Mode',
                                            'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink', 'Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs',
                                            'DC ER(EA)', 'EA Current Slope', 'EA_I_V', 'Delta ITH', 'Delta Iop',
                                            'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V', 'Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH',
                                            'Recipe PN', 'Delta Vf', 'EA_V_I', 'Delta EA_V_I', 'DCER_Class', 'r']
                        data_old = data_old.drop(['r'], axis=1)
                    except:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID',
                                            'Carrier ID', 'BI System ID', 'Operator ID', 'Fixture Position', 'Date',
                                            'Time',
                                            'System Version', 'PN', 'Recipe Name', 'Test Stage', 'LD Test Result',
                                            'EA Test Result', 'Overall Result', 'Overall Failure Mode',
                                            'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink', 'Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs',
                                            'DC ER(EA)', 'EA Current Slope', 'EA_I_V', 'Delta ITH', 'Delta Iop',
                                            'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V', 'Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH',
                                            'Recipe PN', 'Delta Vf', 'EA_V_I', 'Delta EA_V_I', 'DCER_Class']
                    data_old['Position'] = data_old['Position'].map(dict_A00)
                    data_old.to_csv(os.path.join(source_file, wjj, wj_dp), index=None, encoding='utf_8_sig')
def update_csv(source_file):
    for wjj in os.listdir(source_file):
        if "DataProcessing" in wjj:
            for wj_dp in os.listdir(os.path.join(source_file,wjj)):
                data_old = pd.read_csv(os.path.join(source_file,wjj,wj_dp), encoding='utf-8',engine='python')
                ROP = ROP1(data_old)
                data_old_1 = data_old[(data_old['Test Stage'] == ROP) & (data_old['Overall Failure Mode'] == "Kink1")]
                data_old_2 = data_old[(data_old['Test Stage'] == ROP) & (data_old['Overall Failure Mode'] == "Kink2")]
                if len(data_old_1) or len(data_old_2):
                    for j in range(len(data_old)):
                        if data_old['Test Stage'].iloc[j] == ROP and data_old['Overall Failure Mode'].iloc[j] in ['Kink1','Kink2']:
                            data_old.loc[j, 'Overall Failure Mode'] = 'Kink Voltage'
                    try:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID','BI System ID', 'Operator ID', 'Fixture Position', 'Date', 'Time',
                                            'System Version', 'PN','Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result','Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink','Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs', 'DC ER(EA)','EA Current Slope','EA_I_V', 'Delta ITH', 'Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I','Delta EA_V_I', 'DCER_Class', 'r']
                        data_old = data_old.drop(['r'], axis=1)
                    except:
                        data_old.columns = ['Index', 'WO', 'Wafer', 'Channel', 'SN', 'Position', 'Fixture ID', 'Carrier ID','BI System ID', 'Operator ID', 'Fixture Position', 'Date', 'Time',
                                            'System Version', 'PN','Recipe Name', 'Test Stage', 'LD Test Result', 'EA Test Result','Overall Result','Overall Failure Mode', 'LD Failure Mode', 'EA Failure Mode', 'ITH', 'Iop',
                                            'SE', 'Kink','Kink Current Point', 'P_max', 'P_mA', 'Vf_mA', 'Rs', 'DC ER(EA)','EA Current Slope','EA_I_V', 'Delta ITH', 'Delta Iop', 'Delta Power', 'Delta SE', 'Delta DCER',
                                            'Delta EA_I_V','Class', 'Kink Voltage', 'BAPower', 'Class2', 'Diff ITH', 'Recipe PN','Delta Vf', 'EA_V_I','Delta EA_V_I', 'DCER_Class']
                    data_old['Position'] = data_old['Position'].map(dict_A00)
                    data_old.to_csv(os.path.join(source_file,wjj,wj_dp), index=None,encoding='utf_8_sig')

dict1={'1_1':'01','1_2':'02','1_3':'03','1_4':'04','2_1':'05','2_2':'06','2_3':'07','2_4':'08','3_1':'09','3_2':'10','3_3':'11','3_4':'12','4_1':'13','4_2':'14','4_3':'15','4_4':'16','5_1':'17','5_2':'18','5_3':'19','5_4':'20','6_1':'21','6_2':'22','6_3':'23','6_4':'24','7_1':'25','7_2':'26','7_3':'27','7_4':'28'}
dict2={'01':'1_1','02':'1_2','03':'1_3','04':'1_4','05':'2_1','06':'2_2','07':'2_3','08':'2_4','09':'3_1','10':'3_2','11':'3_3','12':'3_4','13':'4_1','14':'4_2','15':'4_3','16':'4_4','17':'5_1','18':'5_2','19':'5_3','20':'5_4','21':'6_1','22':'6_2','23':'6_3','24':'6_4','25':'7_1','26':'7_2','27':'7_3','28':'7_4'}
dict3={'1_1':1,'1_2':2,'1_3':3,'1_4':4,'2_1':5,'2_2':6,'2_3':7,'2_4':8,'3_1':9,'3_2':10,'3_3':11,'3_4':12,'4_1':13,'4_2':14,'4_3':15,'4_4':16,'5_1':17,'5_2':18,'5_3':19,'5_4':20,'6_1':21,'6_2':22,'6_3':23,'6_4':24,'7_1':25,'7_2':26,'7_3':27,'7_4':28}
data_LED=pd.read_csv(r"\\10.170.0.16\mfg\Optic Data\TX Data\Burn In Test\zidonghua\kanban.csv", sep=',',encoding = 'gb2312', low_memory=False,on_bad_lines='skip', lineterminator='\n')
dict4 = data_LED.set_index('EQU')['Fix'].to_dict()
dict4={'1#':'A-EQ-0449-001_201901','2#':'A-EQ-0449-002_201902','4#':'A-EQ-0449-004_201904','5#':'A-EQ-0449-005_201905','6#':'A-EQ-0449-006_201906','7#':'A-EQ-0449-007_201907','8#':'A-EQ-0449-008_201908','9#':'A-EQ-0449-009_201909','10#':'A-EQ-0449-010_201910','11#':'A-EQ-0449-011_201911','12#':'A-EQ-0449-012_201912','13#':'A-EQ-0449-013_201913','14#':'A-EQ-0449-014_201914','15#':'A-EQ-0449-015_201915','16#':'A-EQ-0449-016_201916','17#':'A-EQ-0449-017_201917','18#':'A-EQ-0449-018_201918','19#':'A-EQ-0449-019_201919','20#':'A-EQ-0449-020_201920','21#':'A-EQ-0449-021_201921','22#':'A-EQ-0449-022_201922','23#':'A-EQ-0449-023_201923','24#':'A-EQ-0449-024_201924','25#':'A-EQ-0449-025_201925','26#':'A-EQ-0449-026_201926','27#':'A-EQ-0449-027_201927','28#':'A-EQ-0449-028_201928','29#':'A-EQ-0449-029_201929','32#':'A-EQ-0449-032_201932','33#':'A-EQ-0449-033_201933','34#':'A-EQ-0449-034_201934','35#':'A-EQ-0449-035_201935','36#':'A-EQ-0449-036_201936','37#':'A-EQ-0449-037_201937','38#':'A-EQ-0449-038_201938','39#':'A-EQ-0449-039_201939','40#':'A-EQ-0449-040_201940','41#':'A-EQ-0449-041_201941','42#':'A-EQ-0449-042_201942','43#':'A-EQ-0449-043_201943','44#':'A-EQ-0449-044_201944','45#':'A-EQ-0449-045_201945','46#':'A-EQ-0449-046_201946','47#':'A-EQ-0449-047_201947','48#':'A-EQ-0449-048_201948','49#':'A-EQ-0449-049_201949','50#':'A-EQ-0449-050_201950','51#':'A-EQ-0449-051_201951','52#':'A-EQ-0449-052_202052','53#':'A-EQ-0449-053_202053','54#':'A-EQ-0449-054_201954','55#':'A-EQ-0449-055_201955','56#':'A-EQ-0449-056_201956','57#':'A-EQ-0449-057_201957','58#':'A-EQ-0449-058_201958','59#':'A-EQ-0449-059_201959','60#':'A-EQ-0449-060_202060','61#':'A-EQ-0449-061_202061','62#':'A-EQ-0449-062_202062','63#':'A-EQ-0449-063_202063','64#':'A-EQ-0449-064_202064','65#':'A-EQ-0449-065_202065','66#':'A-EQ-0449-066_202066','67#':'A-EQ-0449-067_202067','68#':'A-EQ-0449-068_202068','69#':'A-EQ-0449-069_202169','70#':'A-EQ-0449-070_202170','71#':'A-EQ-0449-071_202171','72#':'A-EQ-0449-072_202172','73#':'A-EQ-0449-073_202173','74#':'A-EQ-0449-074_202174','75#':'A-EQ-0449-075_202175','76#':'A-EQ-0449-076_202176','77#':'A-EQ-0449-077_202177','78#':'A-EQ-0449-078_202178','79#':'A-EQ-0449-079_202079','80#':'A-EQ-0449-080_202080','81#':'A-EQ-0449-081_202081','82#':'A-EQ-0449-082_202082','83#':'A-EQ-0449-083_202083','84#':'A-EQ-0449-084_202184','85#':'A-EQ-0449-085_202185','86#':'A-EQ-0449-086_202186','87#':'A-EQ-0449-087_202287','88#':'A-EQ-0449-088_202188','89#':'A-EQ-0449-089_202189','90#':'A-EQ-0449-090_202190','91#':'A-EQ-0449-091_202191','92#':'A-EQ-0449-092_202192','93#':'A-EQ-0449-093_202193','94#':'A-EQ-0449-094_202194','95#':'A-EQ-0449-095_202195','96#':'A-EQ-0449-096_202196','97#':'A-EQ-0449-097_202197','98#':'A-EQ-0449-098_202198','99#':'A-EQ-0449-099_202199','100#':'A-EQ-0449-100_2021100','101#':'A-EQ-0449-101_2021101','102#':'A-EQ-0449-102_2022102','103#':'A-EQ-0449-103_2021103','104#':'A-EQ-0449-104_2022104'}
global fix0
fix0=dict4[Equ]
dict5 = data_LED.set_index('EQU')['terminal_id'].to_dict()
# terminal_id=dict5[Equ]
terminal_id="TLTMLP10782"


def refresh_current_time_1(x,y):
    global bbb
    Status_lists[4 * x + y]=1
    cc=1
    dd=1
    ee = 1
    work_str_time = '20' + aaa[(str(x + 1) + '_' + str(y + 1))][4].get()
    time_array = time.strptime(work_str_time, "%Y-%m-%d %H:%M:%S")
    work_time = time.mktime(time_array)
    path_SysInfo = r'D:\Chroma\BISystem\SysInfo'
    while Status_lists[4 * x + y]:
        now_time = int(time.time())
        diff_time = int(now_time - work_time)
        down_minute = diff_time // 60
        down_second = diff_time % 60
        down_hour = 0
        if down_minute > 60:
            down_hour = down_minute // 60
            down_minute = down_minute % 60
        down_time = str(down_hour).zfill(2) + ':' + str(down_minute).zfill(2) + ':' + str(down_second).zfill(
            2)
        aaa[(str(x + 1) + '_' + str(y + 1))][5].set(down_time)
        if down_minute % 5==0 and dd==1:
            if down_second<10:
                try:
                    path_ymd=find_new_file(os.path.join(path_SysInfo,str(datetime.datetime.now()).replace("-","")[0:8]))
                    df_SysInfo=pd.read_csv(path_ymd,sep=',', low_memory=False, on_bad_lines='skip', lineterminator='\n')
                    if df_SysInfo['Temperature Status'].iloc[x*4+y]!="Normal" and str(df_SysInfo['Temperature Status'].iloc[x*4+y])!="nan":
                        if "+温度异常" not in str(bbb[(str(x + 1) + '_' + str(y + 1))][6].get()):
                        # if ee:
                            aaa[(str(x + 1) + '_' + str(y + 1))][6].set(bbb[(str(x + 1) + '_' + str(y + 1))][6].get() + "+温度异常")
                            ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(foreground='Red')
                            ee=0
                            update_sql_3(x, y)
                    else:
                        if ee==0:
                            aaa[(str(x + 1) + '_' + str(y + 1))][6].set(bbb[(str(x + 1) + '_' + str(y + 1))][6].get().replace('+温度异常',''))
                            ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(foreground='Black')
                            update_sql_3(x, y)
                except:
                    1
            if down_hour >=MFG_hour(zzz[(str(x + 1) + '_' + str(y + 1))][7]):
            # if down_minute % 10 == 0 and dd == 1:
                if os.path.exists(os.path.join(path_onlive,Equ,str(datetime.datetime.now())[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])):
                    path1=os.path.join(path_onlive,Equ,str(datetime.datetime.now())[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])
                    path2 = find_newest_file(path1, zzz[(str(x + 1) + '_' + str(y + 1))][2])
                elif os.path.exists(os.path.join(path_onlive,Equ,str(datetime.datetime.now()+datetime.timedelta(days=-15))[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])):
                    path1=os.path.join(path_onlive,Equ,str(datetime.datetime.now()+datetime.timedelta(days=-15))[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])
                    path2=find_newest_file(path1,zzz[(str(x + 1) + '_' + str(y + 1))][2])
                try:
                    for path3 in os.listdir(path2):
                        if path3[0:4]=='A-EQ':
                            work_time_end = os.path.getmtime(os.path.join(path2, path3))
                            data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'End1'] = TimeStampToTime(work_time_end)
                            if ee==0 and "+温度异常" not in str(bbb[(str(x + 1) + '_' + str(y + 1))][6].get()):
                                aaa[(str(x + 1) + '_' + str(y + 1))][6].set(bbb[(str(x + 1) + '_' + str(y + 1))][6].get() + "+温度异常")
                            for path3_0 in os.listdir(os.path.join(path2,path3)):
                                if path3_0[0:1] != 'R':
                                    try:
                                        df_lv = pd.read_csv((os.path.join(path2, path3, path3_0)),sep=',', low_memory=False, on_bad_lines='skip', lineterminator='\n')
                                    except:
                                        time.sleep(60)
                                        df_lv = pd.read_csv((os.path.join(path2, path3, path3_0)),sep=',', low_memory=False, on_bad_lines='skip', lineterminator='\n')
                                    lv_value=lv(df_lv)
                                    if lv_value<0.65:
                                        aaa[(str(x + 1) + '_' + str(y + 1))][6].set(bbb[(str(x + 1) + '_' + str(y + 1))][6].get()+"+良率异常")

                            A00(path2, path3)



                            try:
                                if "263-0010-Oclaro 20H-250806" in path2 or "263-0014-Oclaro 20H-250806" in path2:
                                    copy_csv_rows(path2, '600min, ACC 200 at 100C', 10, 20,['3-0hr', '7-10hr', '9-10hr', '10-10hr'], "1200min", 8, 17)
                                elif "263-0105-Oclaro 20H-250806" in path2:
                                    copy_csv_rows(path2, '600min, ACC 200 at 90C', 10, 20,['3-0hr', '7-10hr', '8-10hr', '10-10hr'], "1200min", 8, 17)
                                elif "263-0174-Lmt(A6) 20H-250806" in path2:
                                    copy_csv_rows(path2, '600min, ACC 500 at 74C', 10, 20,['3-0hr','6-10hr','8-10hr','9-10hr','10-10hr'], "1200min", 8, 17)
                                elif "263-0109-BRCM 24H-250806" in path2:
                                    copy_csv_rows(path2, '720min, ACC 400 at 65.5C', 12, 24,['3-0hr','6-12hr','7-12hr'], "1440min", 8, 31)
                                elif "263-0010-Oclaro 20H-251011" in path2 or "263-0014-Oclaro 20H-251011" in path2:
                                    copy_csv_rows_LUM(path2, '10min, ACC 200 at 100C', 10, 20,['3-0hr','7-0hr','9-0hr','10-0hr'], "1200min", 8, 17)
                                elif "263-0105-Oclaro 20H-251011" in path2:
                                    copy_csv_rows_LUM(path2, '10min, ACC 200 at 90C', 10, 20,['3-0hr', '7-0hr', '8-0hr', '10-0hr'], "1200min", 8, 17)
                                elif '263-0107-Sum 8H-250522' in path2 or '263-0109-BRCM 24H-250522' in path2 or '263-0135-Sum 8H-250522' in path2 or '263-0141-YJ 48H-250522' in path2 or '263-0150-LM 10H-250522' in path2 or '263-0152-YJ 48H-250522' in path2:
                                    update_csv(path2)
                            except Exception as e7:
                                logger.exception(path2)
                                logger.exception(e7)

                            for path3_1 in os.listdir(path2):
                                if 'OPS' in path3_1:
                                    run_time_start=os.path.getmtime(os.path.join(path2,path3_1))
                                    data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Start2'] = TimeStampToTime(run_time_start)
                                    data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] = 'Uninstalling'
                                    data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Notes'] = bbb[(str(x + 1) + '_' + str(y + 1))][6].get()
                                    ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
                                    # dd=0
                                    data.to_csv(os.path.join(path_save, Equ + '.csv'), encoding='utf_8_sig')
                                    update_sql_2(run_time_start, work_time_end, x, y)

                            work_time = work_time_end
                            dd = 0
                except Exception as e4:
                    logger.exception(str(Equ) + str(zzz[(str(x + 1) + '_' + str(y + 1))][7]) + str(zzz[(str(x + 1) + '_' + str(y + 1))][4]) + str(zzz[(str(x + 1) + '_' + str(y + 1))][2]))
                    logger.exception(e4)
        window.update()
        time.sleep(1)

def refresh_current_time_end(x,y):
    try:
        if os.path.exists(os.path.join(path_onlive,Equ,str(datetime.datetime.now())[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])):
            path1=os.path.join(path_onlive,Equ,str(datetime.datetime.now())[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])
            path2 = find_newest_file(path1, zzz[(str(x + 1) + '_' + str(y + 1))][2])
        elif os.path.exists(os.path.join(path_onlive,Equ,str(datetime.datetime.now()+datetime.timedelta(days=-15))[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])):
            path1=os.path.join(path_onlive,Equ,str(datetime.datetime.now()+datetime.timedelta(days=-15))[0:7],zzz[(str(x + 1) + '_' + str(y + 1))][7],zzz[(str(x + 1) + '_' + str(y + 1))][4])
            path2=find_newest_file(path1,zzz[(str(x + 1) + '_' + str(y + 1))][2])
        for path3 in os.listdir(path2):
            if path3[0:4]=='A-EQ':
                work_time_end = os.path.getmtime(os.path.join(path2,path3))
                for path3_1 in os.listdir(path2):
                    if 'OPS' in path3_1:
                        run_time_start=os.path.getmtime(os.path.join(path2,path3_1))
                        update_sql_2(run_time_start, work_time_end, x, y)
                A00(path2, path3)
    except Exception as e5:
        logger.exception(str(Equ)+str(zzz[(str(x + 1) + '_' + str(y + 1))][7])+str(zzz[(str(x + 1) + '_' + str(y + 1))][4])+str(zzz[(str(x + 1) + '_' + str(y + 1))][2]))
        logger.exception(e5)


def refresh_current_time_2(x,y):
    Status_lists[4 * x + y]=1
    work_str_time=zzz[(str(x + 1) + '_' + str(y + 1))][11]
    time_array = time.strptime(work_str_time, "%Y-%m-%d %H:%M:%S")
    work_time = time.mktime(time_array)
    while Status_lists[4 * x + y]:
        now_time = int(time.time())
        diff_time = int(now_time - work_time)
        down_minute = diff_time // 60
        down_second = diff_time % 60
        down_hour = 0
        if down_minute > 60:
            down_hour = down_minute // 60
            down_minute = down_minute % 60
        down_time = str(down_hour).zfill(2) + ':' + str(down_minute).zfill(2) + ':' + str(down_second).zfill(
            2)
        aaa[(str(x + 1) + '_' + str(y + 1))][5].set(down_time)
        window.update()
        time.sleep(1)
def refresh_current_time(x,y):
    Status_lists[4 * x + y] = 1
    work_str_time = '20' + aaa[(str(x + 1) + '_' + str(y + 1))][4].get()
    time_array = time.strptime(work_str_time, "%Y-%m-%d %H:%M:%S")
    work_time = time.mktime(time_array)
    while Status_lists[4 * x + y]:
        now_time = int(time.time())
        diff_time = int(now_time - work_time)
        down_minute = diff_time // 60
        down_second = diff_time % 60
        down_hour = 0
        if down_minute > 60:
            down_hour = down_minute // 60
            down_minute = down_minute % 60
        down_time = str(down_hour).zfill(2) + ':' + str(down_minute).zfill(2) + ':' + str(down_second).zfill(
            2)
        aaa[(str(x + 1) + '_' + str(y + 1))][5].set(down_time)
        window.update()
        time.sleep(1)

def download_1():
    x = 0
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_2():
    x = 0
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_3():
    x = 0
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_4():
    x = 0
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_5():
    x = 1
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_6():
    x = 1
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_7():
    x = 1
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_8():
    x = 1
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_9():
    x = 2
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_10():
    x = 2
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_11():
    x = 2
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_12():
    x = 2
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_13():
    x = 3
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_14():
    x = 3
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_15():
    x = 3
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_16():
    x = 3
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_17():
    x = 4
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_18():
    x = 4
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_19():
    x = 4
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_20():
    x = 4
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_21():
    x = 5
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_22():
    x = 5
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_23():
    x = 5
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_24():
    x = 5
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_25():
    x = 6
    y = 0
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_26():
    x = 6
    y = 1
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_27():
    x = 6
    y = 2
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)
def download_28():
    x = 6
    y = 3
    if zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Running':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
        refresh_current_time_1(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13]=='Repairing':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        refresh_current_time(x, y)
    elif zzz[(str(x + 1) + '_' + str(y + 1))][13] == 'Uninstalling':
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Yellow')
        refresh_current_time_2(x, y)

def download_1_0():
    t1 = threading.Thread(target=download_1)
    t1.setDaemon(True)
    t1.start()
def download_2_0():
    t1 = threading.Thread(target=download_2)
    t1.setDaemon(True)
    t1.start()
def download_3_0():
    t1 = threading.Thread(target=download_3)
    t1.setDaemon(True)
    t1.start()
def download_4_0():
    t1 = threading.Thread(target=download_4)
    t1.setDaemon(True)
    t1.start()
def download_5_0():
    t1 = threading.Thread(target=download_5)
    t1.setDaemon(True)
    t1.start()
def download_6_0():
    t1 = threading.Thread(target=download_6)
    t1.setDaemon(True)
    t1.start()
def download_7_0():
    t1 = threading.Thread(target=download_7)
    t1.setDaemon(True)
    t1.start()
def download_8_0():
    t1 = threading.Thread(target=download_8)
    t1.setDaemon(True)
    t1.start()
def download_9_0():
    t1 = threading.Thread(target=download_9)
    t1.setDaemon(True)
    t1.start()
def download_10_0():
    t1 = threading.Thread(target=download_10)
    t1.setDaemon(True)
    t1.start()
def download_11_0():
    t1 = threading.Thread(target=download_11)
    t1.setDaemon(True)
    t1.start()
def download_12_0():
    t1 = threading.Thread(target=download_12)
    t1.setDaemon(True)
    t1.start()
def download_13_0():
    t1 = threading.Thread(target=download_13)
    t1.setDaemon(True)
    t1.start()
def download_14_0():
    t1 = threading.Thread(target=download_14)
    t1.setDaemon(True)
    t1.start()
def download_15_0():
    t1 = threading.Thread(target=download_15)
    t1.setDaemon(True)
    t1.start()
def download_16_0():
    t1 = threading.Thread(target=download_16)
    t1.setDaemon(True)
    t1.start()
def download_17_0():
    t1 = threading.Thread(target=download_17)
    t1.setDaemon(True)
    t1.start()
def download_18_0():
    t1 = threading.Thread(target=download_18)
    t1.setDaemon(True)
    t1.start()
def download_19_0():
    t1 = threading.Thread(target=download_19)
    t1.setDaemon(True)
    t1.start()
def download_20_0():
    t1 = threading.Thread(target=download_20)
    t1.setDaemon(True)
    t1.start()
def download_21_0():
    t1 = threading.Thread(target=download_21)
    t1.setDaemon(True)
    t1.start()
def download_22_0():
    t1 = threading.Thread(target=download_22)
    t1.setDaemon(True)
    t1.start()
def download_23_0():
    t1 = threading.Thread(target=download_23)
    t1.setDaemon(True)
    t1.start()
def download_24_0():
    t1 = threading.Thread(target=download_24)
    t1.setDaemon(True)
    t1.start()
def download_25_0():
    t1 = threading.Thread(target=download_25)
    t1.setDaemon(True)
    t1.start()
def download_26_0():
    t1 = threading.Thread(target=download_26)
    t1.setDaemon(True)
    t1.start()
def download_27_0():
    t1 = threading.Thread(target=download_27)
    t1.setDaemon(True)
    t1.start()
def download_28_0():
    t1 = threading.Thread(target=download_28)
    t1.setDaemon(True)
    t1.start()

# terminal_id = "TLTMLP10901"

def call_sn_move_in(sns, terminal_id, user_id):
    wsdl_url = "http://10.170.0.82:8082/EquipInfoService/SN_MoveInOutService.svc?wsdl"
    settings = Settings(strict=False, xml_huge_tree=True)  # 避免 XML 解析问题
    client = Client(wsdl=wsdl_url, settings=settings)
    response=0
    try:
        # 指定目标命名空间和操作名
        for sn in sns:
            response = client.service.SN_MOVE_IN(SN=sn,TERMINALID=terminal_id,USERID=user_id)
            # print(sn,response,terminal_id, user_id)
        return response
    except Exception as e:
        return f"但是调用失败: {str(e)}"

def call_sn_move_out(sns, terminal_id, user_id):
    wsdl_url = 'http://10.170.0.82:8082/EquipInfoService/SN_MoveInOutService.svc?wsdl'
    endpoint = 'http://10.170.0.82:8082/EquipInfoService/SN_MoveInOutService.svc/basic'
    SOAP_NS = 'http://schemas.xmlsoap.org/soap/envelope/'  # SOAP 1.1命名空间
    DATA_NS = 'http://tempuri.org/'
    IMPORTS_NS = 'http://tempuri.org/Imports'
    service_name = "SN_MOVE_OUT_OT"
    soap_action = f'http://tempuri.org/ISN_MoveInOutService/{service_name}'
    def validate_length(value, param_name, max_length=50):
        """验证参数长度并在超长时截断"""
        if value is None:
            return ""
        if len(value) > max_length:
            return value[:max_length]
        return value
    def build_soap_request(sn, terminal_id, user_id, used_material, get_parameter,chip_ids=None, panel_ids=None, tool_ids=None):
        """构建完整的SOAP请求XML（使用SOAP 1.1协议）"""
        envelope = ET.Element(f'{{{SOAP_NS}}}Envelope')
        envelope.set(f'xmlns:soap', SOAP_NS)
        envelope.set(f'xmlns:tem', DATA_NS)
        envelope.set(f'xmlns:q', IMPORTS_NS)
        header = ET.SubElement(envelope, f'{{{SOAP_NS}}}Header')
        body = ET.SubElement(envelope, f'{{{SOAP_NS}}}Body')
        method_name = f'{{{DATA_NS}}}{service_name}'
        method_elem = ET.SubElement(body, method_name)
        params = [('SN', sn),('TERMINALID', terminal_id),('USERID', user_id),('USEDMATERIAL', used_material),('GETPARAMETER', get_parameter)]
        for name, value in params:
            elem = ET.SubElement(method_elem, f'{{{DATA_NS}}}{name}')
            elem.text = validate_length(str(value), name)
        request_elem = ET.SubElement(method_elem, f'{{{DATA_NS}}}request')
        panel_info = ET.SubElement(request_elem, f'{{{IMPORTS_NS}}}RequestPanelInfo')
        panel_params = [('ChipIDList', chip_ids), ('PanelID', panel_ids), ('ToolID', tool_ids)]
        rough_xml = ET.tostring(envelope, encoding='utf-8')
        parsed = minidom.parseString(rough_xml)
        return parsed.toprettyxml(indent="  ", encoding='utf-8')
    def send_soap_request(xml_data):
        """发送SOAP请求并处理响应"""
        headers = {'Content-Type': 'text/xml; charset=utf-8', 'SOAPAction': f'"{soap_action}"'}
        try:
            response = requests.post(
                endpoint,
                data=xml_data,
                headers=headers,
                timeout=10
            )
            if response.status_code != 200:
                content_type = response.headers.get('Content-Type', '')
                if 'text/xml' in content_type or 'application/xml' in content_type:
                    try:
                        root = ET.fromstring(response.content)
                        fault_string = root.find('.//faultstring')
                        if fault_string is not None:
                            print(f"SOAP错误信息: {fault_string.text}")
                    except:
                        pass
                return None
            try:
                root = ET.fromstring(response.content)
                namespaces = {'soap': SOAP_NS,'tem': DATA_NS,'q': IMPORTS_NS}
                result_elem = None
                if result_elem is None:
                    result_elem = root.find(f'.//{{{DATA_NS}}}{service_name}Result')
                if result_elem is None:
                    result_elem = root.find(f'.//{{{IMPORTS_NS}}}{service_name}Result')
                if result_elem is None:
                    result_elem = root.find(f'.//*{service_name}Result')
                if result_elem is not None:
                    return result_elem.text
                return response.text
            except ET.ParseError:
                return response.text
        except requests.exceptions.RequestException as e:
            print(f"请求失败: {e}")
            return None
        except Exception as e:
            print(f"处理响应时出错: {e}")
            return None

    terminal_id = terminal_id
    user_id = user_id
    used_material = ""
    get_parameter = ""
    chip_ids = ""
    panel_ids = ""
    tool_ids = ""
    response = 0
    try:
        for sn in sns:
            soap_xml = build_soap_request(sn, terminal_id, user_id,used_material, get_parameter,chip_ids, panel_ids, tool_ids)
            response = send_soap_request(soap_xml)
            # print(sn,response)
        return response
    except Exception as e:
        return f"但是调用失败: {str(e)}"
def call_sn_bidui(SN,Recipe,MachineId, TERMINALID, USERID,Language):
    wsdl_url = "http://10.170.0.82:8082/EquipInfoService/SN_MoveInOutService.svc?wsdl"
    settings = Settings(strict=False, xml_huge_tree=True)  # 避免 XML 解析问题
    client = Client(wsdl=wsdl_url, settings=settings)
    try:
        response1 = client.service.BurnInMoveInByLot(
            SN=SN,
            Recipe=Recipe,
            MachineId=MachineId,
            TERMINALID=TERMINALID,
            USERID=USERID,
            Language=Language
        )
    except Exception as e:
        response1= f"但是调用失败: {str(e)}"
    try:
        response2 = client.service.BurnInMoveOutByLot(
            SN=SN,
            Recipe=Recipe,
            MachineId=MachineId,
            TERMINALID=TERMINALID,
            USERID=USERID,
            Language=Language
        )
    except Exception as e:
        response2= f"但是调用失败: {str(e)}"
    return str(response1) + "_" + str(response2)
def update_0(x,y,str1,str2):
    Status_lists[4 * x + y] = 0
    # time.sleep(3)
    global data
    result0 = 1
    try:
        df1 = pd.read_csv(os.path.join(path_dut, str2 + "_" + str1 + ".csv"), header=None, usecols=[0, 1])
        # print(str2, str1)

        response=call_sn_move_in(df1.iloc[25:25+int(df1.iloc[1,1]),1].tolist(), terminal_id, df1.iloc[2,1]) #应该不用改
        if "OK" not in response:
            result0 = 0
            message = str(x + 1) + '_' + str(y + 1) + " MES异常，确认开始?\n" + str2 + "_" + str1 + "_" + str(response)
            logger.exception(message)
            result0 = askokcancel('确定 | 取消', message)
        if result0:
            try:
                data = data.drop(axis=0, index=Equ + "-" + str(x + 1) + '_' + str(y + 1), inplace=False)
            except:
                1
            zzz[(str(x + 1) + '_' + str(y + 1))] = []
            df = pd.DataFrame(
                columns=['ID', 'Equ', 'Fix_ID', 'Fix_Position', 'WorkOrder', 'OperatorID', 'CarrierTotalDUT', 'RecipeName',
                         'PN', 'Start1', 'Start2', 'End1', 'End2', 'Status', 'Notes'])
            df1.set_index([0], inplace=True)
            df1 = df1.T
            now = datetime.datetime.now()
            aaa[(str(x + 1) + '_' + str(y + 1))][0].set(df1['WorkOrder'].iloc[0])
            aaa[(str(x + 1) + '_' + str(y + 1))][1].set(df1['PN'].iloc[0])
            aaa[(str(x + 1) + '_' + str(y + 1))][2].set(df1['RecipeName'].iloc[0])
            if df1['FixutreBarcode'].iloc[0][-4:]==22:
                aaa[(str(x + 1) + '_' + str(y + 1))][3].set(df1['FixutreBarcode'].iloc[0][-4:])
            else:
                aaa[(str(x + 1) + '_' + str(y + 1))][3].set(df1['FixutreBarcode'].iloc[0][-5:])
            aaa[(str(x + 1) + '_' + str(y + 1))][4].set(str(now)[2:19])
            ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Green')
            ID = Equ + "-" + str(x + 1) + '_' + str(y + 1)
            zzz[(str(x + 1) + '_' + str(y + 1))].append(ID)
            zzz[(str(x + 1) + '_' + str(y + 1))].append(Equ)
            zzz[(str(x + 1) + '_' + str(y + 1))].append(df1['FixutreBarcode'].iloc[0])
            zzz[(str(x + 1) + '_' + str(y + 1))].append(str(x + 1) + '_' + str(y + 1))
            zzz[(str(x + 1) + '_' + str(y + 1))].append(df1['WorkOrder'].iloc[0])
            zzz[(str(x + 1) + '_' + str(y + 1))].append(df1['OperatorID'].iloc[0])
            zzz[(str(x + 1) + '_' + str(y + 1))].append(df1['CarrierTotalDUT'].iloc[0])
            zzz[(str(x + 1) + '_' + str(y + 1))].append(df1['RecipeName'].iloc[0])
            zzz[(str(x + 1) + '_' + str(y + 1))].append(df1['PN'].iloc[0])
            zzz[(str(x + 1) + '_' + str(y + 1))].append(str(now)[0:19])
            zzz[(str(x + 1) + '_' + str(y + 1))].append('')
            zzz[(str(x + 1) + '_' + str(y + 1))].append('')
            zzz[(str(x + 1) + '_' + str(y + 1))].append('')
            zzz[(str(x + 1) + '_' + str(y + 1))].append('Running')
            zzz[(str(x + 1) + '_' + str(y + 1))].append('')
            df.loc[len(df)] = zzz[(str(x + 1) + '_' + str(y + 1))]
            df.set_index(['ID'], inplace=True)
            data = pd.concat([data, df], axis=0)
            data.to_csv(os.path.join(path_save, Equ + '.csv'), encoding='utf_8_sig')
            update_sql_1(ID)
            refresh_current_time_1(x, y)
    except:
        121212

def repair_0(x,y,str1,str2):
    df11 = pd.read_csv(r'\\10.170.0.16\mfg\Optic Data\TX Data\Burn In Test\zidonghua\kanban3.csv', sep=',', skiprows=1, names=['Person', 'Password'],
                       low_memory=False, on_bad_lines='skip', lineterminator='\n')
    df11[['Person', 'Password']] = df11[['Person', 'Password']].astype(str)
    df111 = df11[(df11['Person'] == str2)]
    if len(df111) > 0:
        Status_lists[4 * x + y] = 0
        time.sleep(3)
        global data
        try:
            data = data.drop(axis=0, index=Equ + "-" + str(x + 1) + '_' + str(y + 1), inplace=False)
        except:
            1
        df = pd.DataFrame()
        df = pd.DataFrame(columns=['ID', 'Equ', 'Fix_Position', 'Start1', 'End2', 'Status', 'Notes'])
        zzz[(str(x + 1) + '_' + str(y + 1))] = []
        now = datetime.datetime.now()
        aaa[(str(x + 1) + '_' + str(y + 1))][4].set(str(now)[2:19])
        aaa[(str(x + 1) + '_' + str(y + 1))][6].set(str(str1)+":"+str2)
        ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='Red')
        ID = Equ + "-" + str(x + 1) + '_' + str(y + 1)
        zzz[(str(x + 1) + '_' + str(y + 1))].append(ID)
        zzz[(str(x + 1) + '_' + str(y + 1))].append(Equ)
        zzz[(str(x + 1) + '_' + str(y + 1))].append(str(x + 1) + '_' + str(y + 1))
        zzz[(str(x + 1) + '_' + str(y + 1))].append(str(now)[0:19])
        zzz[(str(x + 1) + '_' + str(y + 1))].append('')
        zzz[(str(x + 1) + '_' + str(y + 1))].append('Repairing')
        zzz[(str(x + 1) + '_' + str(y + 1))].append(str1)
        df.loc[len(df)] = zzz[(str(x + 1) + '_' + str(y + 1))]
        df.set_index(['ID'], inplace=True)
        data = pd.concat([data, df], axis=0)
        data.to_csv(os.path.join(path_save, Equ + '.csv'), encoding='utf_8_sig')
        repair_sql(now, x, y)
    else:
        tk.messagebox.showinfo('提示', '用户名不存在！')

def datastart_1():
    x=0
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa1
        aaaa1 = 1
        # window1.destroy()
        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa1
        aaaa1 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        # window1 = tk.Toplevel()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa1
            aaaa1=1
            window1.destroy()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
        # window1.grab_set()
        # window1.protocol("WM_DELETE_WINDOW", on_closing)
        # window1.wait_window()

def datastart_2():
    x=0
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa2
        aaaa2 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa2
        aaaa2 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        # window1 = tk.Toplevel()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa2
            aaaa2=1
            window1.destroy()
        window1.protocol("WM_DELETE_WINDOW", on_closing)

        window1.mainloop()
        # window1.grab_set()
        # window1.protocol("WM_DELETE_WINDOW", on_closing)
        # window1.wait_window()
def datastart_3():
    x=0
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa3
        aaaa3 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa3
        aaaa3 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        # window1 = tk.Toplevel()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa3
            aaaa3=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_4():
    x=0
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa4
        aaaa4 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa4
        aaaa4 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa4
            aaaa4=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_5():
    x=1
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa5
        aaaa5 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa5
        aaaa5 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa5
            aaaa5=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_6():
    x=1
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa6
        aaaa6 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa6
        aaaa6 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa6
            aaaa6=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_7():
    x=1
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa7
        aaaa7 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa7
        aaaa7 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa7
            aaaa7=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_8():
    x=1
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa8
        aaaa8 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa8
        aaaa8 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa8
            aaaa8=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_9():
    x=2
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa9
        aaaa9 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa9
        aaaa9 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa9
            aaaa9=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_10():
    x=2
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa10
        aaaa10 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa10
        aaaa10 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa10
            aaaa10=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_11():
    x=2
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa11
        aaaa11 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa11
        aaaa11 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa11
            aaaa11=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_12():
    x=2
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa12
        aaaa12 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa12
        aaaa12 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa12
            aaaa12=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_13():
    x=3
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa13
        aaaa13 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa13
        aaaa13 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa13
            aaaa13=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_14():
    x=3
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa14
        aaaa14 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa14
        aaaa14 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa14
            aaaa14=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_15():
    x=3
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa15
        aaaa15 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa15
        aaaa15 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa15
            aaaa15=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_16():
    x=3
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa16
        aaaa16 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa16
        aaaa16 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa16
            aaaa16=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_17():
    x=4
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa17
        aaaa17 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa17
        aaaa17 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa17
            aaaa17=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_18():
    x=4
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa18
        aaaa18 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa18
        aaaa18 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa18
            aaaa18=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_19():
    x=4
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa19
        aaaa19 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa19
        aaaa19 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa19
            aaaa19=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_20():
    x=4
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa20
        aaaa20 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa20
        aaaa20 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa20
            aaaa20=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_21():
    x=5
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa21
        aaaa21 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa21
        aaaa21 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa21
            aaaa21=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_22():
    x=5
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa22
        aaaa22 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa22
        aaaa22 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa22
            aaaa22=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_23():
    x=5
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa23
        aaaa23 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa23
        aaaa23 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa23
            aaaa23=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_24():
    x=5
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa24
        aaaa24 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa24
        aaaa24 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa24
            aaaa24=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_25():
    x=6
    y=0
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa25
        aaaa25 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa25
        aaaa25 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa25
            aaaa25=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_26():
    x=6
    y=1
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa26
        aaaa26 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa26
        aaaa26 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa26
            aaaa26=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_27():
    x=6
    y=2
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa27
        aaaa27 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa27
        aaaa27 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa27
            aaaa27=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()
def datastart_28():
    x=6
    y=3
    def update():
        str1=entryname1.get()
        str2=entryname2.get()
        window1.destroy()
        update_0(x, y,str1,str2)
        global aaaa28
        aaaa28 = 1

        # refresh_current_time_1(x, y)
    def repair():
        str1 = entryname3.get()
        str2 = str(entryname4.get())
        repair_0(x, y, str1, str2)
        global aaaa28
        aaaa28 = 1
        window1.destroy()
        refresh_current_time(x, y)

    result = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:
        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] != 'Idling':
            tk.messagebox.showinfo('提示', '请先结束当前状态！')
            result = 1
    if result == 0:
        window1 = tk.Tk()
        window1.title(str(x+1)+"_"+str(y+1))
        window1.geometry('800x300+100+0')
        window1['background'] = 'white'
        window1.wm_attributes('-topmost', True)
        fix=fix0 + dict1[(str(x + 1) + '_' + str(y + 1))]
        inputpath1 = tk.StringVar(master=window1,value=fix)
        label1 = Label(window1, text='Fix:')
        label1.place(x=20, y=30)
        entryname1 = Entry(window1, textvariable=inputpath1, width=30)
        entryname1.place(x=70, y=30)
        inputpath2 = tk.StringVar(master=window1)
        label2 = Label(window1, text='WO:')
        label2.place(x=300, y=30)
        entryname2 = Entry(window1, textvariable=inputpath2, width=30)
        entryname2.place(x=350, y=30)
        for dut in os.listdir(path_dut):
            try:
                if dut.split("_")[1]+"_"+dut.split("_")[2].split(".")[0]==entryname1.get():
                    t0 = datetime.datetime.now()
                    t=os.path.getmtime(os.path.join(path_dut,dut))
                    t1 = datetime.datetime.fromtimestamp(t)
                    dtime=(t0-t1)/datetime.timedelta(seconds=3600)
                    if dtime < 1:
                        inputpath2.set(dut.split("_")[0])
            except:
                1
        inputpath3 = tk.StringVar(master=window1)
        label3 = Label(window1, text='故障原因:')
        label3.place(x=20, y=200)
        entryname3 = ttk.Combobox(window1, textvariable=inputpath3, width=30)
        entryname3['values'] = ('维修','保养','切机','待料','工程验证','同层良率异常','同层BI延迟')
        entryname3.place(x=100, y=200)
        entryname3.current(0)

        inputpath4 = tk.StringVar(master=window1)
        label4 = Label(window1, text='人员:')
        label4.place(x=20, y=230)
        entryname4 = Entry(window1, textvariable=inputpath4, width=10)
        entryname4.place(x=60, y=230)

        b1 = tk.Button(window1, text='作业记录', width=15, height=2, command=update)
        b1.place(x=600, y=30)
        b2 = tk.Button(window1, text='故障上报', width=15, height=2, command=repair)
        b2.place(x=600, y=200)
        def on_closing():
            global aaaa28
            aaaa28=1
            window1.destroy()

        # window1.grab_set()
        window1.protocol("WM_DELETE_WINDOW", on_closing)
        window1.mainloop()




def datastart_1_0():
    global aaaa1
    if aaaa1 == 1:
        aaaa1 = 0
        t1 = threading.Thread(target=datastart_1)
        t1.setDaemon(True)
        t1.start()
def datastart_2_0():
    global aaaa2
    if aaaa2 == 1:
        aaaa2 = 0
        t1 = threading.Thread(target=datastart_2)
        t1.setDaemon(True)
        t1.start()
def datastart_3_0():
    global aaaa3
    if aaaa3 == 1:
        aaaa3 = 0
        t1 = threading.Thread(target=datastart_3)
        t1.setDaemon(True)
        t1.start()
def datastart_4_0():
    global aaaa4
    if aaaa4 == 1:
        aaaa4 = 0
        t1 = threading.Thread(target=datastart_4)
        t1.setDaemon(True)
        t1.start()
def datastart_5_0():
    global aaaa5
    if aaaa5 == 1:
        aaaa5 = 0
        t1 = threading.Thread(target=datastart_5)
        t1.setDaemon(True)
        t1.start()
def datastart_6_0():
    global aaaa6
    if aaaa6 == 1:
        aaaa6 = 0
        t1 = threading.Thread(target=datastart_6)
        t1.setDaemon(True)
        t1.start()
def datastart_7_0():
    global aaaa7
    if aaaa7 == 1:
        aaaa7 = 0
        t1 = threading.Thread(target=datastart_7)
        t1.setDaemon(True)
        t1.start()
def datastart_8_0():
    global aaaa8
    if aaaa8 == 1:
        aaaa8 = 0
        t1 = threading.Thread(target=datastart_8)
        t1.setDaemon(True)
        t1.start()
def datastart_9_0():
    global aaaa9
    if aaaa9 == 1:
        aaaa9 = 0
        t1 = threading.Thread(target=datastart_9)
        t1.setDaemon(True)
        t1.start()
def datastart_10_0():
    global aaaa10
    if aaaa10 == 1:
        aaaa10 = 0
        t1 = threading.Thread(target=datastart_10)
        t1.setDaemon(True)
        t1.start()
def datastart_11_0():
    global aaaa11
    if aaaa11 == 1:
        aaaa11 = 0
        t1 = threading.Thread(target=datastart_11)
        t1.setDaemon(True)
        t1.start()
def datastart_12_0():
    global aaaa12
    if aaaa12 == 1:
        aaaa12 = 0
        t1 = threading.Thread(target=datastart_12)
        t1.setDaemon(True)
        t1.start()
def datastart_13_0():
    global aaaa13
    if aaaa13 == 1:
        aaaa13 = 0
        t1 = threading.Thread(target=datastart_13)
        t1.setDaemon(True)
        t1.start()
def datastart_14_0():
    global aaaa14
    if aaaa14 == 1:
        aaaa14 = 0
        t1 = threading.Thread(target=datastart_14)
        t1.setDaemon(True)
        t1.start()
def datastart_15_0():
    global aaaa15
    if aaaa15 == 1:
        aaaa15 = 0
        t1 = threading.Thread(target=datastart_15)
        t1.setDaemon(True)
        t1.start()
def datastart_16_0():
    global aaaa16
    if aaaa16 == 1:
        aaaa16 = 0
        t1 = threading.Thread(target=datastart_16)
        t1.setDaemon(True)
        t1.start()
def datastart_17_0():
    global aaaa17
    if aaaa17 == 1:
        aaaa17 = 0
        t1 = threading.Thread(target=datastart_17)
        t1.setDaemon(True)
        t1.start()
def datastart_18_0():
    global aaaa18
    if aaaa18 == 1:
        aaaa18 = 0
        t1 = threading.Thread(target=datastart_18)
        t1.setDaemon(True)
        t1.start()
def datastart_19_0():
    global aaaa19
    if aaaa19 == 1:
        aaaa19 = 0
        t1 = threading.Thread(target=datastart_19)
        t1.setDaemon(True)
        t1.start()
def datastart_20_0():
    global aaaa20
    if aaaa20 == 1:
        aaaa20 = 0
        t1 = threading.Thread(target=datastart_20)
        t1.setDaemon(True)
        t1.start()
def datastart_21_0():
    global aaaa21
    if aaaa21 == 1:
        aaaa21 = 0
        t1 = threading.Thread(target=datastart_21)
        t1.setDaemon(True)
        t1.start()
def datastart_22_0():
    global aaaa22
    if aaaa22 == 1:
        aaaa22 = 0
        t1 = threading.Thread(target=datastart_22)
        t1.setDaemon(True)
        t1.start()
def datastart_23_0():
    global aaaa23
    if aaaa23 == 1:
        aaaa23 = 0
        t1 = threading.Thread(target=datastart_23)
        t1.setDaemon(True)
        t1.start()
def datastart_24_0():
    global aaaa24
    if aaaa24 == 1:
        aaaa24 = 0
        t1 = threading.Thread(target=datastart_24)
        t1.setDaemon(True)
        t1.start()
def datastart_25_0():
    global aaaa25
    if aaaa25 == 1:
        aaaa25 = 0
        t1 = threading.Thread(target=datastart_25)
        t1.setDaemon(True)
        t1.start()
def datastart_26_0():
    global aaaa26
    if aaaa26 == 1:
        aaaa26 = 0
        t1 = threading.Thread(target=datastart_26)
        t1.setDaemon(True)
        t1.start()
def datastart_27_0():
    global aaaa27
    if aaaa27 == 1:
        aaaa27 = 0
        t1 = threading.Thread(target=datastart_27)
        t1.setDaemon(True)
        t1.start()
def datastart_28_0():
    global aaaa28
    if aaaa28 == 1:
        aaaa28 = 0
        t1 = threading.Thread(target=datastart_28)
        t1.setDaemon(True)
        t1.start()

def dataend(x,y):
    global data
    global bbb
    result=0
    result1 = 0
    if Equ + "-" + str(x + 1) + '_' + str(y + 1) in data.index:

        if data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] == 'Running':
            result = askokcancel('确定 | 取消', '程序可能正在运行中，确认结束?')
            if result:
                # result1 = 1
                # refresh_current_time_end(x, y)

                root = tk.Toplevel()
                root.title(str(x + 1) + '_' + str(y + 1))
                root.geometry("420x240")  # 增加窗口高度确保按钮可见
                root.resizable(False, False)  # 禁止调整窗口大小
                main_frame = tk.Frame(root, padx=20, pady=15)
                main_frame.pack(fill="both", expand=True)
                var = tk.IntVar()
                var.set(1)
                frame = tk.LabelFrame(main_frame, text="请选择是否同步过MES", padx=10, pady=10)
                frame.pack(fill="x", pady=(0, 15))  # 底部增加间距
                option1 = tk.Radiobutton(frame, text="结束并过MES", variable=var, value=1)
                option1.pack(anchor="w", pady=5, padx=5)
                option2 = tk.Radiobutton(frame, text="仅结束", variable=var, value=2)
                option2.pack(anchor="w", pady=5, padx=5)
                df1 = pd.read_csv(os.path.join(path_dut, zzz[(str(x + 1) + '_' + str(y + 1))][4] + "_" +zzz[(str(x + 1) + '_' + str(y + 1))][2] + ".csv"), header=None,usecols=[0, 1])

                def show_selection_end():
                    nonlocal result1
                    result1 = 1
                    choice = var.get()
                    root.destroy()
                    if choice == 1:
                        # response = call_sn_move_out(df1.iloc[25:25 + int(df1.iloc[1, 1]), 1].tolist(), terminal_id,df1.iloc[2, 1])
                        response = 'OK:Scanned:128/128;Scrapped:1;WaitRework:0'
                        if "OK" not in response:
                            message = str(x + 1) + '_' + str(y + 1) + " MES异常，确认结束?\n" + zzz[(str(x + 1) + '_' + str(y + 1))][4] + "_" + zzz[(str(x + 1) + '_' + str(y + 1))][2] + "_" + str(response)
                            logger.exception(message)
                            result1 = askokcancel('确定 | 取消', message)
                        else:
                            list1 = response.split(";")[0].split(":")[2].split("/")
                            try:
                                if list1[0] == list1[1]:
                                    def get_op_id():
                                        root = tk.Tk()
                                        # root = tk.Toplevel()
                                        root.withdraw()
                                        op_id = simpledialog.askstring("请输入工号", "请输入人员工号:", parent=root)
                                        root.destroy()
                                        return op_id

                                    # dut = int(list1[0])
                                    wo = zzz[(str(x + 1) + '_' + str(y + 1))][4]
                                    recipename = zzz[(str(x + 1) + '_' + str(y + 1))][7]
                                    equ = Equ.split("#")[0]
                                    terminal_jcl_id = 'TLTMLP7610'
                                    op_id = get_op_id()
                                    language='zh-CN'
                                    # print(dut, wo, recipename, equ, terminal_jcl_id, op_id)
                                    response_bd=call_sn_bidui(wo,recipename,equ,terminal_jcl_id,op_id,language)
                                    if response_bd !='OK_OK':
                                        tk.messagebox.showinfo('提示', '出料过站失败，请联系领班或技术人员处理！'+"\n"+response_bd)
                                        update_sql_4(wo, recipename, equ, terminal_jcl_id,op_id,language, response_bd)

                            # except:
                            #     1234
                            except Exception as e12:
                                logger.exception(zzz[(str(x + 1) + '_' + str(y + 1))][4],response)
                                logger.exception(e12)

                button_frame = tk.Frame(main_frame)
                button_frame.pack(fill="x", pady=5)
                confirm_button = tk.Button(button_frame, text="确认选择", command=show_selection_end, width=15, padx=5,pady=5)
                confirm_button.pack()  # 默认居中显示
                root.grab_set()
                root.protocol("WM_DELETE_WINDOW", root.destroy)
                root.wait_window()
                if result1:
                    refresh_current_time_end(x, y)

        elif data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] == 'Repairing':
            result = askokcancel('确定 | 取消', '设备异常，请先找技术人员确认，确认结束?')
            if result:
                result1 = 1
        elif data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] == 'Uninstalling' and '良率异常' in str(data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Notes']):
            result = askokcancel('确定 | 取消', '良率异常，请先找技术人员确认再出料，确认结束?')
            if result:
                result1 = 1
                df1 = pd.read_csv(os.path.join(path_dut, zzz[(str(x + 1) + '_' + str(y + 1))][4] + "_" +zzz[(str(x + 1) + '_' + str(y + 1))][2] + ".csv"), header=None,usecols=[0, 1])
                # print(zzz[(str(x + 1) + '_' + str(y + 1))][4], zzz[(str(x + 1) + '_' + str(y + 1))][2])
                response = call_sn_move_out(df1.iloc[25:25 + int(df1.iloc[1, 1]), 1].tolist(), terminal_id,df1.iloc[2, 1])
                if "OK" not in response:
                    result1 = 0
                    message = str(x + 1) + '_' + str(y + 1) + " MES异常，确认结束?\n" + \
                              zzz[(str(x + 1) + '_' + str(y + 1))][4] + "_" + \
                              zzz[(str(x + 1) + '_' + str(y + 1))][2] + "_" + str(
                        response)
                    logger.exception(message)
                    result1 = askokcancel('确定 | 取消', message)
                else:
                    list1 = response.split(";")[0].split(":")[2].split("/")
                    try:
                        if list1[0] == list1[1]:
                            def get_op_id():
                                root = tk.Toplevel()
                                root.withdraw()
                                op_id = simpledialog.askstring("请输入工号", "请输入人员工号:", parent=root)
                                root.destroy()
                                return op_id

                            # dut = int(list1[0])
                            wo = zzz[(str(x + 1) + '_' + str(y + 1))][4]
                            recipename = zzz[(str(x + 1) + '_' + str(y + 1))][7]
                            equ = Equ.split("#")[0]
                            terminal_jcl_id = 'TLTMLP7610'
                            op_id = get_op_id()
                            language = 'zh-CN'
                            # print(dut, wo, recipename, equ, terminal_jcl_id, op_id)
                            response_bd = call_sn_bidui(wo, recipename, equ, terminal_jcl_id, op_id, language)
                            if response_bd != 'OK_OK':
                                tk.messagebox.showinfo('提示', '出料过站失败，请联系领班或技术人员处理！' + "\n" + response_bd)
                                update_sql_4(wo, recipename, equ, terminal_jcl_id, op_id, language, response_bd)

                    # except:
                    #     1234
                    except Exception as e12:
                        logger.exception(zzz[(str(x + 1) + '_' + str(y + 1))][4], response)
                        logger.exception(e12)
        else:
            result = askokcancel('确定 | 取消', '确认结束?')
            if result:
                result1 = 1
                df1 = pd.read_csv(os.path.join(path_dut, zzz[(str(x + 1) + '_' + str(y + 1))][4] + "_" +zzz[(str(x + 1) + '_' + str(y + 1))][2] + ".csv"), header=None,usecols=[0, 1])
                # print(zzz[(str(x + 1) + '_' + str(y + 1))][4], zzz[(str(x + 1) + '_' + str(y + 1))][2])
                response = call_sn_move_out(df1.iloc[25:25 + int(df1.iloc[1, 1]), 1].tolist(), terminal_id,df1.iloc[2, 1])
                if "OK" not in response:
                    result1 = 0
                    message = str(x + 1) + '_' + str(y + 1) + " MES异常，确认结束?\n" + \
                              zzz[(str(x + 1) + '_' + str(y + 1))][4] + "_" + \
                              zzz[(str(x + 1) + '_' + str(y + 1))][2] + "_" + str(
                        response)
                    logger.exception(message)
                    result1 = askokcancel('确定 | 取消', message)
                else:
                    list1 = response.split(";")[0].split(":")[2].split("/")
                    try:
                        if list1[0] == list1[1]:
                            def get_op_id():
                                root = tk.Toplevel()
                                root.withdraw()
                                op_id = simpledialog.askstring("请输入工号", "请输入人员工号:", parent=root)
                                root.destroy()
                                return op_id

                            # dut = int(list1[0])
                            wo = zzz[(str(x + 1) + '_' + str(y + 1))][4]
                            recipename = zzz[(str(x + 1) + '_' + str(y + 1))][7]
                            equ = Equ.split("#")[0]
                            terminal_jcl_id = 'TLTMLP7610'
                            op_id = get_op_id()
                            language = 'zh-CN'
                            # print(dut, wo, recipename, equ, terminal_jcl_id, op_id)
                            response_bd = call_sn_bidui(wo, recipename, equ, terminal_jcl_id, op_id, language)
                            if response_bd != 'OK_OK':
                                tk.messagebox.showinfo('提示', '出料过站失败，请联系领班或技术人员处理！' + "\n" + response_bd)
                                update_sql_4(wo, recipename, equ, terminal_jcl_id, op_id, language, response_bd)

                    # except:
                    #     1234
                    except Exception as e12:
                        logger.exception(zzz[(str(x + 1) + '_' + str(y + 1))][4], response)
                        logger.exception(e12)

        if result and result1:
            Status_lists[4 * x + y] = 0
            # time.sleep(3)
            now = datetime.datetime.now()
            data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'End2'] = str(now)[0:19]
            data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Status'] = 'Over'
            data.loc[Equ + "-" + str(x + 1) + '_' + str(y + 1), 'Notes'] = bbb[(str(x + 1) + '_' + str(y + 1))][6].get()
            data = data.drop(axis=0, index=Equ + "-" + str(x + 1) + '_' + str(y + 1), inplace=False)
            ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(background='White')
            ccc[(str(x + 1) + '_' + str(y + 1))][0].configure(foreground='Black')
            aaa[(str(x + 1) + '_' + str(y + 1))][0].set('')
            aaa[(str(x + 1) + '_' + str(y + 1))][1].set('')
            aaa[(str(x + 1) + '_' + str(y + 1))][2].set('')
            aaa[(str(x + 1) + '_' + str(y + 1))][3].set('')
            aaa[(str(x + 1) + '_' + str(y + 1))][4].set(str(now)[2:19])
            aaa[(str(x + 1) + '_' + str(y + 1))][5].set('')
            aaa[(str(x + 1) + '_' + str(y + 1))][6].set('')
            data.to_csv(os.path.join(path_save, Equ + '.csv'), encoding='utf_8_sig')
            end_sql(now, x, y)
def dataend_1():
    x=0
    y=0
    dataend(x, y)
def dataend_2():
    x=0
    y=1
    dataend(x, y)
def dataend_3():
    x=0
    y=2
    dataend(x, y)
def dataend_4():
    x=0
    y=3
    dataend(x, y)
def dataend_5():
    x=1
    y=0
    dataend(x, y)
def dataend_6():
    x=1
    y=1
    dataend(x, y)
def dataend_7():
    x=1
    y=2
    dataend(x, y)
def dataend_8():
    x=1
    y=3
    dataend(x, y)
def dataend_9():
    x=2
    y=0
    dataend(x, y)
def dataend_10():
    x=2
    y=1
    dataend(x, y)
def dataend_11():
    x=2
    y=2
    dataend(x, y)
def dataend_12():
    x=2
    y=3
    dataend(x, y)
def dataend_13():
    x=3
    y=0
    dataend(x, y)
def dataend_14():
    x=3
    y=1
    dataend(x, y)
def dataend_15():
    x=3
    y=2
    dataend(x, y)
def dataend_16():
    x=3
    y=3
    dataend(x, y)
def dataend_17():
    x=4
    y=0
    dataend(x, y)
def dataend_18():
    x=4
    y=1
    dataend(x, y)
def dataend_19():
    x=4
    y=2
    dataend(x, y)
def dataend_20():
    x=4
    y=3
    dataend(x, y)
def dataend_21():
    x=5
    y=0
    dataend(x, y)
def dataend_22():
    x=5
    y=1
    dataend(x, y)
def dataend_23():
    x=5
    y=2
    dataend(x, y)
def dataend_24():
    x=5
    y=3
    dataend(x, y)
def dataend_25():
    x=6
    y=0
    dataend(x, y)
def dataend_26():
    x=6
    y=1
    dataend(x, y)
def dataend_27():
    x=6
    y=2
    dataend(x, y)
def dataend_28():
    x=6
    y=3
    dataend(x, y)

def dataend_1_0():
    t1 = threading.Thread(target=dataend_1)
    t1.setDaemon(True)
    t1.start()
def dataend_2_0():
    t1 = threading.Thread(target=dataend_2)
    t1.setDaemon(True)
    t1.start()
def dataend_3_0():
    t1 = threading.Thread(target=dataend_3)
    t1.setDaemon(True)
    t1.start()
def dataend_4_0():
    t1 = threading.Thread(target=dataend_4)
    t1.setDaemon(True)
    t1.start()
def dataend_5_0():
    t1 = threading.Thread(target=dataend_5)
    t1.setDaemon(True)
    t1.start()
def dataend_6_0():
    t1 = threading.Thread(target=dataend_6)
    t1.setDaemon(True)
    t1.start()
def dataend_7_0():
    t1 = threading.Thread(target=dataend_7)
    t1.setDaemon(True)
    t1.start()
def dataend_8_0():
    t1 = threading.Thread(target=dataend_8)
    t1.setDaemon(True)
    t1.start()
def dataend_9_0():
    t1 = threading.Thread(target=dataend_9)
    t1.setDaemon(True)
    t1.start()
def dataend_10_0():
    t1 = threading.Thread(target=dataend_10)
    t1.setDaemon(True)
    t1.start()
def dataend_11_0():
    t1 = threading.Thread(target=dataend_11)
    t1.setDaemon(True)
    t1.start()
def dataend_12_0():
    t1 = threading.Thread(target=dataend_12)
    t1.setDaemon(True)
    t1.start()
def dataend_13_0():
    t1 = threading.Thread(target=dataend_13)
    t1.setDaemon(True)
    t1.start()
def dataend_14_0():
    t1 = threading.Thread(target=dataend_14)
    t1.setDaemon(True)
    t1.start()
def dataend_15_0():
    t1 = threading.Thread(target=dataend_15)
    t1.setDaemon(True)
    t1.start()
def dataend_16_0():
    t1 = threading.Thread(target=dataend_16)
    t1.setDaemon(True)
    t1.start()
def dataend_17_0():
    t1 = threading.Thread(target=dataend_17)
    t1.setDaemon(True)
    t1.start()
def dataend_18_0():
    t1 = threading.Thread(target=dataend_18)
    t1.setDaemon(True)
    t1.start()
def dataend_19_0():
    t1 = threading.Thread(target=dataend_19)
    t1.setDaemon(True)
    t1.start()
def dataend_20_0():
    t1 = threading.Thread(target=dataend_20)
    t1.setDaemon(True)
    t1.start()
def dataend_21_0():
    t1 = threading.Thread(target=dataend_21)
    t1.setDaemon(True)
    t1.start()
def dataend_22_0():
    t1 = threading.Thread(target=dataend_22)
    t1.setDaemon(True)
    t1.start()
def dataend_23_0():
    t1 = threading.Thread(target=dataend_23)
    t1.setDaemon(True)
    t1.start()
def dataend_24_0():
    t1 = threading.Thread(target=dataend_24)
    t1.setDaemon(True)
    t1.start()
def dataend_25_0():
    t1 = threading.Thread(target=dataend_25)
    t1.setDaemon(True)
    t1.start()
def dataend_26_0():
    t1 = threading.Thread(target=dataend_26)
    t1.setDaemon(True)
    t1.start()
def dataend_27_0():
    t1 = threading.Thread(target=dataend_27)
    t1.setDaemon(True)
    t1.start()
def dataend_28_0():
    t1 = threading.Thread(target=dataend_28)
    t1.setDaemon(True)
    t1.start()

for k in range(layer):
    for j in range(4):
        outent_ent = []
        ent_str = []
        lab=[]
        label_0 = Label(window, text=(str(k+1) + '_' + str(j + 1)+"："), bg='white')
        label_1 = Label(window, text=('工单:'), bg='white')
        label_2 = Label(window, text=('料号:'), bg='white')
        label_3 = Label(window, text=('程式:'), bg='white')
        label_4 = Label(window, text=('Fix:'), bg='white')
        label_5 = Label(window, text=('Start:'), bg='white')
        label_6 = Label(window, text=('计时:'), bg='white')
        label_7 = Label(window, text=('备注:'), bg='white')
        label_0.place(x=(20 + j * 420), y=(0 + k * 140), anchor='nw', width=30, height=20)
        label_1.place(x=(50 + j * 420), y=(20 + k * 140), anchor='nw', width=35, height=15)
        label_2.place(x=(210 + j * 420), y=(20 + k * 140), anchor='nw', width=35, height=15)
        label_3.place(x=(50 + j * 420), y=(40 + k * 140), anchor='nw', width=35, height=15)
        label_4.place(x=(265 + j * 420), y=(40 + k * 140), anchor='nw', width=35, height=15)
        label_5.place(x=(50 + j * 420), y=(60 + k * 140), anchor='nw', width=35, height=15)
        label_6.place(x=(220 + j * 420), y=(60 + k * 140), anchor='nw', width=35, height=15)
        label_7.place(x=(50 + j * 420), y=(80 + k * 140), anchor='nw', width=35, height=15)

        try:
            ent_1 = tk.StringVar(value=zzz[(str(k + 1) + '_' + str(j + 1))][4])
            ent_2 = tk.StringVar(value=zzz[(str(k + 1) + '_' + str(j + 1))][8])
            ent_3 = tk.StringVar(value=zzz[(str(k + 1) + '_' + str(j + 1))][7])
            try:
                ent_4 = tk.StringVar(value=zzz[(str(k + 1) + '_' + str(j + 1))][2][-4:])
                ent_5 = tk.StringVar(value=zzz[(str(k + 1) + '_' + str(j + 1))][9][2:])
            except:
                ent_4 = tk.StringVar()
                ent_5 = tk.StringVar()
            ent_6 = tk.StringVar()
            ent_7 = tk.StringVar(value=zzz[(str(k + 1) + '_' + str(j + 1))][14])
        except:
            ent_1 = tk.StringVar()
            ent_2 = tk.StringVar()
            ent_3 = tk.StringVar()
            ent_4 = tk.StringVar()
            ent_5 = tk.StringVar()
            ent_6 = tk.StringVar()
            ent_7 = tk.StringVar()

        outent_1 = Entry(window, textvariable=ent_1)
        outent_2 = Entry(window, textvariable=ent_2)
        outent_3 = Entry(window, textvariable=ent_3)
        outent_4 = Entry(window, textvariable=ent_4)
        outent_5 = Entry(window, textvariable=ent_5)
        outent_6 = Label(window, textvariable=ent_6)
        outent_7 = Entry(window, textvariable=ent_7,foreground='Red')
        outent_1.place(x=(85 + j * 420), y=(20 + k * 140), anchor='nw', width=120, height=15)
        outent_2.place(x=(245 + j * 420), y=(20 + k * 140), anchor='nw', width=110, height=15)
        outent_3.place(x=(85 + j * 420), y=(40 + k * 140), anchor='nw', width=175, height=15)
        outent_4.place(x=(295 + j * 420), y=(40 + k * 140), anchor='nw', width=60, height=15)
        outent_5.place(x=(85 + j * 420), y=(60 + k * 140), anchor='nw', width=130, height=15)
        outent_6.place(x=(255 + j * 420), y=(60 + k * 140), anchor='nw', width=100, height=15)
        outent_7.place(x=(85 + j * 420), y=(80 + k * 140), anchor='nw', width=270, height=15)
        ent_str.append(ent_1)
        ent_str.append(ent_2)
        ent_str.append(ent_3)
        ent_str.append(ent_4)
        ent_str.append(ent_5)
        ent_str.append(ent_6)
        ent_str.append(ent_7)
        outent_ent.append(outent_1)
        outent_ent.append(outent_2)
        outent_ent.append(outent_3)
        outent_ent.append(outent_4)
        outent_ent.append(outent_5)
        outent_ent.append(outent_6)
        outent_ent.append(outent_7)
        lab.append(label_0)

        aaa[str(k + 1) + '_' + str(j + 1)] = ent_str
        bbb[str(k + 1) + '_' + str(j + 1)] = outent_ent
        ccc[str(k + 1) + '_' + str(j + 1)] = lab
        if k==0 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_1_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_1_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_1_0()
        elif k==0 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_2_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_2_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_2_0()
        elif k==0 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_3_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_3_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_3_0()
        elif k==0 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_4_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_4_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_4_0()
        elif k==1 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_5_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_5_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_5_0()
        elif k==1 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_6_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_6_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_6_0()
        elif k==1 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_7_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_7_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_7_0()
        elif k==1 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_8_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_8_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_8_0()
        elif k==2 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_9_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_9_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_9_0()
        elif k==2 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_10_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_10_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_10_0()
        elif k==2 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_11_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_11_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_11_0()
        elif k==2 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_12_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_12_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_12_0()
        elif k==3 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_13_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_13_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_13_0()
        elif k==3 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_14_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_14_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_14_0()
        elif k==3 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_15_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_15_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_15_0()
        elif k==3 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_16_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_16_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_16_0()
        elif k==4 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_17_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_17_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_17_0()
        elif k==4 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_18_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_18_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_18_0()
        elif k==4 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_19_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_19_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_19_0()
        elif k==4 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_20_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_20_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_20_0()
        elif k==5 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_21_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_21_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_21_0()
        elif k==5 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_22_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_22_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_22_0()
        elif k==5 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_23_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_23_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_23_0()
        elif k==5 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_24_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_24_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_24_0()
        elif k==6 and j==0:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_25_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_25_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_25_0()
        elif k==6 and j==1:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_26_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_26_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_26_0()
        elif k==6 and j==2:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_27_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_27_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_27_0()
        elif k==6 and j==3:
            b1 = tk.Button(window, text='开始', width=3, height=1, command=datastart_28_0)
            b2 = tk.Button(window, text='结束', width=3, height=1, command=dataend_28_0)
            if str(k + 1) + '_' + str(j + 1) in zzz.keys():
                download_28_0()
        b1.place(x=(15 + j * 420), y=(20 + k * 140))
        b2.place(x=(15 + j * 420), y=(65 + k * 140))

window.mainloop()


