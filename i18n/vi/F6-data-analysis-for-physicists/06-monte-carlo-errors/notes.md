---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/notes.md
source_hash: "cc6c477c"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Alan Sokal, một nhà vật lí ở Đại học New York, đặt sai số của các chuỗi Monte Carlo lên một nền vững chắc. Cùng Neal Madras, ông tính ra phương sai của thời gian ước lượng vào năm 1988 [@madras1988]. Các bài giảng của ông ở Cargèse năm 1996 đưa ra cửa sổ lớn dần theo thời gian mà nó đo [@sokal1997]. Quy ước của ông, với số hạng một nửa trong $\tau_\mathrm{int}$, là quy ước của chương này. Các nhà thống kê và chương trình `emcee` tính thời gian gấp đôi của ông.
:::

::: note {for=history}
H. Flyvbjerg và H. G. Petersen viết phương pháp khối thành một công thức thực hành cho các mô phỏng phân tử vào năm 1989 [@flyvbjerg1989]. Cách chia đôi chuỗi của họ không cần chọn cửa sổ, và nó cho thấy vùng phẳng chỉ trong vài dòng kết quả. Các nhà vật lí và hóa học vẫn dùng nó dưới tên của họ.
:::

::: note {for=history}
Bradley Efron, một nhà thống kê ở Stanford, đưa ra bootstrap vào năm 1979 [@efron1979]. Ông đặt nó cạnh jackknife. Maurice Quenouille đã nghĩ ra phương pháp ấy năm 1949 để hiệu chỉnh độ chệch của một ước lượng. John Tukey biến nó thành một cách tính sai số năm 1958. Cái tên lấy từ câu nói về việc tự kéo mình lên bằng quai giày của chính mình. Dữ liệu tự cho sai số của mình mà không cần công thức. Phương pháp cần máy tính, và nó lan rộng cùng máy tính trong những năm 1980. Efron và Robert Tibshirani viết sách giáo khoa về nó năm 1993 [@efron1993].
:::

::: note {for=history}
Hans Künsch, một nhà thống kê ở ETH Zürich, đưa bootstrap và jackknife sang các chuỗi có tương quan vào năm 1989 [@kunsch1989]. Ông lấy mẫu lại các khối chồng lên nhau của chuỗi, và bỏ đi từng khối thay vì từng điểm. Ông cho thấy cả hai cho đúng sai số khi các khối dài ra cùng chuỗi, nhưng chậm hơn chuỗi.
:::

## Đi tiếp về đâu

Chương 7 tìm phân bố của một thống kê kiểm định từ các bộ dữ liệu giả. Đó là những bộ dữ liệu mô phỏng giống các mẫu bootstrap, nhưng được rút từ một mô hình.

Bootstrap và jackknife được trình bày như toán học trong math3:P7, và tự tương quan của chuỗi thời gian trong math3:C5.

## Các sách khác

Efron và Tibshirani [@efron1993] dạy bootstrap từ những ví dụ đầu tiên tới các khoảng của nó, với ít toán. Các bài giảng của Sokal [@sokal1997] trình bày sai số của các chuỗi Monte Carlo trong vật lí, với thời gian tự tương quan, cửa sổ của nó và sai số của nó. Chuyên khảo năm 1982 của Efron [@efron1982] đặt jackknife và bootstrap cạnh nhau. Các ghi chép của Young cho các nhà vật lí [@young2015] trình bày cả hai trong vài trang, cùng với độ chệch của các hàm của trung bình.
