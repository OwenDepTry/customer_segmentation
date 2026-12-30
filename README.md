# Phân khúc khách hàng bằng K-Means, DBSCAN và RFM

Dự án dùng học không giám sát (unsupervised learning) để chia khách hàng thành các nhóm có hành vi khác nhau, trên hai bộ dữ liệu:

- **Mall Customers:** 200 khách, phân cụm theo giới tính, tuổi, thu nhập và điểm chi tiêu.
- **Online Retail (trọng tâm):** 541.909 dòng giao dịch, làm sạch rồi tổng hợp thành RFM (Recency, Frequency, Monetary) cho 4.338 khách.

**Xem nhanh:** [notebooks/customer_segmentation.ipynb](notebooks/customer_segmentation.ipynb), đã lưu sẵn toàn bộ biểu đồ và bảng.

## Kết quả

| Bộ dữ liệu | Thuật toán | Tham số | Số cụm | Tỷ lệ nhiễu | Silhouette |
|---|---|---|---|---|---|
| Mall Customers | K-Means | k = 10 | 10 | 0% | 0,421 |
| Mall Customers | DBSCAN | eps = 1,005; min_samples = 8 | 2 | 8,0% | 0,295 |
| Online Retail (RFM) | K-Means | k = 2 | 2 | 0% | 0,433 |
| Online Retail (RFM) | DBSCAN | eps = 0,411; min_samples = 6 | 3 | 2,5% | 0,171 |

*Silhouette của DBSCAN chỉ tính trên điểm không phải nhiễu, nên không so sánh trực tiếp được với K-Means.*

### Hai nhóm khách của Online Retail (K-Means)

| Nhóm | Số khách | Recency (trung vị) | Frequency (trung vị) | Monetary (trung vị) |
|---|---|---|---|---|
| Mua thường xuyên, gần đây | 1.668 (38,5%) | 17 ngày | 6 hóa đơn | 2.058 |
| Mua ít, đã lâu không quay lại | 2.670 (61,5%) | 96 ngày | 1 hóa đơn | 362 |

![Cụm khách hàng Online Retail trên PCA 2D](images/rfm_pca.png)

### Nhận xét

- **Khách hàng trải thành một dải liên tục.** Trên hình PCA, K-Means cắt đôi một đám mây liền khối, nên ranh giới giữa hai nhóm là quy ước chứ không phải khoảng trống tự nhiên.
- **DBSCAN tách theo số hóa đơn.** Hai trong ba cụm gồm toàn khách có đúng 1 hoặc đúng 2 hóa đơn. Phần nhiễu có trung vị Monetary cao gấp khoảng 16 lần mức chung, nên đáng xem riêng thay vì loại bỏ.
- **Trên Mall Customers, DBSCAN chỉ tách theo giới tính,** do biến nhị phân sau chuẩn hóa tạo ra hai khối cách xa nhau.

<details>
<summary>Biểu đồ chọn k và cụm của Mall Customers</summary>

![Chọn k cho RFM](images/rfm_chon_k.png)
![Chọn k cho Mall Customers](images/mall_chon_k.png)
![Cụm Mall Customers trên PCA 2D](images/mall_pca.png)

</details>

## Phương pháp

1. **Làm sạch:** bỏ dòng thiếu mã khách, trùng lặp, hóa đơn hủy, số lượng hoặc đơn giá không dương. Còn lại 392.692 dòng (72,5%).
2. **RFM:** ngày tham chiếu là ngày giao dịch cuối cùng cộng 1.
3. **Biến đổi:** `log1p` cho biến lệch mạnh, sau đó chuẩn hóa bằng `StandardScaler`.
4. **K-Means:** chọn k từ 2 đến 10 bằng Elbow Method và Silhouette Score.
5. **DBSCAN:** `min_samples` bằng 2 lần số đặc trưng, `eps` lấy tại điểm gấp của k-distance plot.
6. **Diễn giải:** lập bảng trung bình và trung vị theo đơn vị gốc, vẽ cụm bằng PCA 2D.

## Hạn chế

- k mặc định rơi vào mép khoảng thử ở cả hai bộ dữ liệu (10 và 2), nên cần cân nhắc thêm mục tiêu kinh doanh trước khi chốt số nhóm.
- Đơn mua gốc của hóa đơn hủy vẫn tính vào Monetary, vì dữ liệu không có mã liên kết hai bên.
- Khoảng 25% dòng giao dịch thiếu mã khách, nên kết quả chỉ đại diện cho khách có mã.

## Cách chạy

Cần Python 3.10 trở lên.

```bash
pip install -r requirements.txt
python scripts/download_data.py
jupyter notebook notebooks/customer_segmentation.ipynb
```

Sau đó chọn *Run All*.

## Cấu trúc thư mục

```
customer-segmentation/
├── README.md
├── requirements.txt
├── data/                  # CSV tải về bằng script, không đưa lên GitHub
│   └── README.md
├── images/                # Biểu đồ dùng trong README
├── notebooks/
│   └── customer_segmentation.ipynb
└── scripts/
    └── download_data.py
```

## Công cụ

Python, pandas, NumPy, scikit-learn, matplotlib, seaborn.
