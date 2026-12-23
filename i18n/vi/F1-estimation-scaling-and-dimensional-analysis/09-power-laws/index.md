---
title: Luật lũy thừa trong dữ liệu
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/index.md
source_hash: "92a9ab1c"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:pwl-opening {fig=f1-09-opening width=1}
Số trận động đất có độ lớn từ 4,0 trở lên trong năm năm 2019 đến 2023, trong mỗi khoảng một phần mười độ lớn, lấy từ danh mục ComCat của USGS. Trục số đếm là trục logarit. Đường màu nhấn là định luật Gutenberg-Richter của @sec:pwl-gutenberg-richter, khớp từ độ lớn 5,5 đến 7,5 và vẽ đứt nét ngoài khoảng đó.
:::

Trong năm năm từ 2019 đến 2023, thế giới có khoảng 8800 trận động đất có độ lớn từ 5 trở lên, khoảng 1800 trận mỗi năm. Các trận động đất lớn hiếm hơn nhiều. Mỗi năm có bao nhiêu trận có độ lớn từ 8 trở lên? Danh mục có thể cho bạn biết, nếu bạn đọc nó đúng cách.

@fig:pwl-opening đếm số trận động đất trong mỗi khoảng một phần mười độ lớn. Trục số đếm là trục logarit, và trên độ lớn 4,4 các chấm nằm dọc theo một đường gần thẳng. Mỗi bước một đơn vị độ lớn chia số đếm cho khoảng mười. Bản thân độ lớn là một logarit, nên đường thẳng này là một luật lũy thừa. Dưới 4,4 số đếm lại nhỏ đi, vì danh mục bỏ sót nhiều trận động đất nhỏ.

Chương 8 đã khớp các luật lũy thừa cho các loài thú, và thấy rằng số mũ phụ thuộc vào khoảng của dữ liệu. Chương này coi việc khớp một luật lũy thừa với dữ liệu là một phương pháp riêng. Bạn đọc số mũ trên đồ thị log-log, và học khi nào một đường thẳng trên đó là bằng chứng của một luật lũy thừa. Bạn khớp một đường thẳng bằng bình phương tối thiểu, tìm độ bất định của độ dốc, và kiểm tra các điều kiện của nó. Sau đó bạn tìm giá trị $b$ của động đất trên toàn thế giới từ năm năm của danh mục. Bạn khớp đuôi của một danh sách kích thước bằng hợp lí cực đại. Bạn cũng tìm số chiều fractal của một bờ biển và của những quả bóng giấy do chính bạn vo tròn.

Chương này dùng logarit và các số mũ tỉ lệ của Chương 2 và Chương 7, và phép khớp đường thẳng bằng bình phương tối thiểu của Chương 4 và Chương 8. Math 3.0 trình bày bình phương tối thiểu ở math3:A1 và logarit của một lũy thừa ở math3:N1.

## Mục tiêu

Sau chương này bạn có thể:

- đọc số mũ của một luật lũy thừa trên đồ thị log-log, và nói khi nào một đường thẳng trên đó là bằng chứng của một luật lũy thừa và khi nào không;
- khớp một luật lũy thừa bằng bình phương tối thiểu trên các thang logarit, cho độ bất định của số mũ, và nói khi nào phép khớp có giá trị;
- dùng định luật Gutenberg-Richter, tìm giá trị $b$ của nó từ một danh mục, và tìm số trận động đất lớn mỗi năm;
- tìm số mũ của một đuôi bằng hợp lí cực đại, và nói vì sao biểu đồ tần số cho số mũ chệch;
- tìm một số chiều fractal bằng compa hoặc bằng phép đếm ô, và từ những quả bóng giấy bạn tự vo tròn.

## Bạn đã sẵn sàng chưa?

Chương này dùng logarit và độ dốc của một đường thẳng. Hãy thử các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:oom-log-scales và phần về logarit trong math3:N1.

::: check chk:pwl-ready
1. Tìm $\log_{10} 500$ và $\log_{10} 0.002$.
2. Cho $y = 3 x^{2}$. Viết $\log_{10} y$ theo $\log_{10} x$.
3. Một đường thẳng đi qua các điểm $(1, 2)$ và $(3, 7)$. Tìm độ dốc của nó.
:::

## Dự đoán

Mỗi năm có khoảng 1800 trận động đất có độ lớn từ 5 trở lên. Hãy đoán mỗi năm có bao nhiêu trận có độ lớn từ 8 trở lên: khoảng 900, khoảng 200, khoảng 20 hay khoảng 1? @sec:pwl-gutenberg-richter cho câu trả lời.
