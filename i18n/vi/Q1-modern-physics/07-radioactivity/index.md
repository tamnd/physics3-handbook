---
title: Hiện tượng phóng xạ và định luật phóng xạ
source: content/Q1-modern-physics/07-radioactivity/index.md
source_hash: "4a16dadc"
translator: agent
reviewed_by: ""
---

::: figure fig:dcy-opening {fig=q1-07-opening width=1}
Vết của các hạt alpha phát ra từ một nguồn nhỏ chứa radon và các sản phẩm của nó, như trong buồng mây, vẽ phác theo đúng tỉ lệ. Các vết dừng lại ở ba khoảng cách. Đó là các quãng chạy trong không khí mà Rutherford và Royds đưa ra năm 1909 cho radon và hai sản phẩm của nó [@rutherford1909]. Mỗi hạt nhân phát ra hạt alpha của mình vào một thời điểm mà không ai đoán trước được.
:::

Một nhúm muối radi phát ra hạt alpha không ngừng, năm này qua năm khác. Trong buồng mây, mỗi hạt để lại một vết thẳng gồm những giọt nhỏ, và các vết chỉ có vài độ dài nhất định, @fig:dcy-opening. Mỗi vết đánh dấu lúc một hạt nhân không còn là hạt nhân cũ nữa. Dường như không có gì trong hạt nhân chọn thời điểm ấy: các vết xuất hiện ngẫu nhiên, như những hạt mưa rơi trên mái nhà.

Câu hỏi của chương này: không ai nói được khi nào một hạt nhân radon sẽ phân rã. Vậy làm sao ta có thể nói rằng sau 3,8 ngày một nửa mẫu radon đã mất đi?

Câu trả lời là mọi hạt nhân đều có cùng xác suất phân rã trong mỗi giây, dù nó đã tồn tại bao lâu. Từ giả thiết duy nhất ấy suy ra định luật phân rã theo hàm mũ, chu kì bán rã và độ tản mạn của số đếm trong máy dò. Với từng hạt nhân, quy tắc chỉ là một xác suất. Với nhiều hạt nhân, định luật đủ chính xác để định tuổi một tảng đá hàng tỉ năm tuổi.

Mục 1 phân loại các tia thành alpha, beta và gamma theo điện tích và quãng chạy, rồi viết mỗi phân rã thành một phương trình (@sec:dcy-three-rays). Mục 2 suy ra định luật phóng xạ từ một xác suất không đổi trong mỗi giây, rồi khớp nó với số liệu năm 1900 của Rutherford (@sec:dcy-decay-law). Mục 3 đếm số phân rã trong những khoảng thời gian ngắn và kiểm tra định luật Poisson bằng các số đếm năm 1910 (@sec:dcy-poisson). Mục 4 lần theo các chuỗi phân rã (@sec:dcy-chains), và Mục 5 tìm năng lượng của phân rã từ các khối lượng (@sec:dcy-energy). Mục 6 định tuổi đá và xương (@sec:dcy-dating). Trong thí nghiệm của Mục 7, bạn đếm bức xạ phông trong phòng mình và của muối ăn kiêng (@sec:dcy-geiger-lab), và Mục 8 điểm lại sáu quan niệm sai (@sec:dcy-misconceptions).

## Mục tiêu

- Phân biệt tia alpha, beta và gamma theo điện tích, quãng chạy và độ lệch của chúng trong từ trường. Viết các phân rã bảo toàn $Z$ và $A$.
- Suy ra định luật phóng xạ từ xác suất phân rã không đổi trong một đơn vị thời gian, và dùng hằng số phóng xạ, thời gian sống trung bình và chu kì bán rã.
- Khớp số liệu thoron năm 1900 của Rutherford với một hàm mũ, kèm theo độ bất định của chu kì bán rã.
- Suy ra định luật Poisson cho số đếm trong những khoảng thời gian bằng nhau. Kiểm tra định luật bằng phép kiểm định $\chi^2$ trên các số đếm của Rutherford, Geiger và Bateman.
- Giải bài toán chuỗi gồm một hạt nhân mẹ và một hạt nhân con, và giải thích cân bằng thế kỉ.
- Tính năng lượng của phân rã từ các khối lượng, và định tuổi mẫu vật bằng cacbon 14 và bằng phương pháp kali-argon.

## Kiến thức cần có

Từ Chương 1, bạn cần các tia của urani (@sec:cri-new-rays). Từ Chương 2, bạn cần động lượng của hạt nhanh (@eq:fst-pc-from-k) và đơn vị electronvôn (@sec:fst-units). Từ Chương 6, bạn cần hạt nhân gồm proton và neutron (@sec:rth-protons-neutrons). Từ E1, bạn cần chuyển động tròn của hạt mang điện trong từ trường (@sec:mag-motion). Từ F2, bạn cần định luật Poisson (@sec:dis-poisson) và phân bố Gauss (@sec:dis-gaussian). Về toán, bạn cần hàm mũ và hàm lôgarit (math3:N1, Chương 16) cùng phương trình vi phân tuyến tính cấp một (math3:N1, Chương 17). Phân bố Poisson được trình bày trong math3:P1, Chương 5.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Một mẫu radon có chu kì bán rã 3,8 ngày. Sau 7,6 ngày còn lại bao nhiêu phần của mẫu, và sau 38 ngày thì sao?
2. Một hạt nhân radon đã không phân rã suốt mười ngày. Xác suất để nó phân rã trong giây tiếp theo lớn hơn, nhỏ hơn hay bằng xác suất của một hạt nhân mới?
3. Một máy đếm cho 100 số đếm trong một phút từ một nguồn ổn định. Bạn dự đoán số đếm của phút tiếp theo nằm vào khoảng giữa những giá trị nào?
4. Một hạt alpha và một electron, cùng có năng lượng vài MeV, bay qua cùng một từ trường. Hạt nào bị lệch nhiều hơn, và nhiều hơn chừng bao nhiêu?
