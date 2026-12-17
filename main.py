"""CLI Python penghitung saldo kas kecil dari saldo awal, pemasukan, dan daftar pengeluaran."""
import argparse
def saldo_kas(awal,pemasukan,pengeluaran):
    total_keluar=sum(pengeluaran)
    return awal+pemasukan-total_keluar,total_keluar
def main():
    p=argparse.ArgumentParser(description="Hitung kas kecil"); p.add_argument("awal",type=float); p.add_argument("masuk",type=float); p.add_argument("keluar",type=float,nargs="*"); a=p.parse_args()
    s,k=saldo_kas(a.awal,a.masuk,a.keluar); print(f"Total pengeluaran: Rp{k:,.0f}\nSaldo kas kecil: Rp{s:,.0f}")
if __name__=="__main__": main()
