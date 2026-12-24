---
title: Quang phổ hiđrô và mẫu nguyên tử Bohr
source: content/Q1-modern-physics/08-bohr-model/index.md
source_hash: "ec71deb9"
translator: agent
reviewed_by: ""
---

::: figure fig:bhr-opening {fig=q1-08-opening width=1}
Các vạch nhìn thấy của hiđrô, vẽ bằng màu của chúng, với bước sóng trong không khí lấy từ Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. Các vạch dưới $\qty{400}{nm}$ thuộc vùng tử ngoại gần, nơi mắt gần như không thấy. Chúng dồn về giới hạn của dãy tại $\qty{364.6}{nm}$.
:::

Cho dòng điện chạy qua một ống thuỷ tinh chứa hiđrô, ống phát ánh sáng hồng. Qua cách tử, ánh sáng hồng ấy tách thành bốn vạch sắc nét: đỏ, lam lục, lam và tím, @fig:bhr-opening. Sau vạch tím còn nhiều vạch nữa, mờ dần và sít lại, tới một bờ tại $\qty{364.6}{nm}$. Giữa các vạch, các nguyên tử không phát ra gì. Ánh sáng yếu ở giữa, chẳng hạn gần $\qty{600}{nm}$, đến từ những phân tử hiđrô mà dòng điện chưa tách ra.

Câu hỏi của chương: nguyên tử hiđrô phát sáng ở $\qty{656.28}{nm}$ trong không khí mà không bao giờ ở $\qty{600}{nm}$. Vì sao lại là những con số này, và ta có tính được chúng tới bốn chữ số không?

Năm 1913 Niels Bohr đưa ra câu trả lời [@bohr1913]. Ông giữ hạt nhân của Chương 6 và phá vỡ vật lí cổ điển ở hai chỗ. Electron chỉ ở trên những quỹ đạo nhất định, và chỉ phát sáng khi nhảy từ quỹ đạo này sang quỹ đạo khác. Với hai quy tắc ấy và hằng số Planck, ông tính ra hằng số trong công thức Balmer, một hằng số đã chờ lời giải thích suốt 28 năm. Hình ảnh electron chạy trên đường tròn của Bohr là sai, như Tập Q2 sẽ cho thấy. Nhưng các năng lượng của hiđrô mà ông tìm ra đúng tới khoảng một phần $10^5$. Hằng số trong công thức của ông nay là một trong những hằng số được biết chính xác nhất của vật lí.

Mục 1 xếp các vạch của hiđrô thành dãy và tìm ra quy tắc của Rydberg và của Ritz (@sec:bhr-hydrogen-lines). Mục 2 dựng mẫu nguyên tử Bohr và suy ra bán kính, tốc độ và năng lượng của các quỹ đạo (@sec:bhr-bohr-model). Mục 3 tính hằng số Rydberg từ các hằng số tự nhiên và kể cách đo nó ngày nay (@sec:bhr-rydberg-constant). Mục 4 cho proton chuyển động và tìm ra hiđrô nặng (@sec:bhr-reduced-mass). Ở Mục 5, bạn tính bốn vạch nhìn thấy và so chúng với các vạch đo được, cột mốc của tập này (@sec:bhr-milestone). Mục 6 chỉ ra chỗ mẫu thất bại (@sec:bhr-limits), còn Mục 7 tìm thấy chính những vạch ấy trong Mặt Trời và trong ngọn lửa. Trong bài thí nghiệm của Mục 8, bạn đo chúng trong ánh nắng và trong ngọn lửa có muối, và Mục 9 gom lại sáu quan niệm sai.

## Mục tiêu

- Viết công thức Rydberg cho các dãy của hiđrô, và đổi qua lại giữa bước sóng trong chân không và trong không khí.
- Phát biểu các tiên đề năm 1913 của Bohr, và suy ra bán kính, tốc độ và năng lượng của các quỹ đạo.
- Tính hằng số Rydberg $R_\infty$ từ các hằng số, và giải thích vì sao nó được biết chính xác đến thế.
- Dùng khối lượng rút gọn để có các hằng số $R_\mathrm{H}$ và $R_\mathrm{D}$, và giải thích Urey đã tìm ra đơteri như thế nào.
- Dự đoán các vạch Balmer với khối lượng rút gọn, khớp với NIST tới bốn chữ số có nghĩa, và gọi tên phần còn dư.
- Dùng mẫu cho các ion có một electron, và nói nó thất bại ở đâu.
- Giải thích vì sao chất khí chỉ hấp thụ những vạch bắt đầu từ mức có nguyên tử nằm, và khớp các mức của natri bằng độ hụt lượng tử.
- Đo các vạch trong ánh nắng và trong ngọn lửa có muối bằng phép chuẩn hoá bậc ba, và kết hợp các độ bất định có tương quan.

## Kiến thức cần có

Từ Chương 1, bạn cần công thức Balmer và sự sụp đổ của nguyên tử cổ điển (@sec:cri-atoms). Từ Chương 2, bạn cần electronvôn (@sec:fst-units), và từ Chương 4, năng lượng của photon, $E = h\nu$ (@eq:pho-photon-energy). Từ Chương 6, bạn cần hạt nhân và lực Coulomb tác dụng lên electron (@eq:rth-coulomb). Từ M1, bạn cần gia tốc trên đường tròn (@sec:circular-motion) và mômen động lượng của một hạt (@sec:angular-momentum-of-a-particle). Phần toán là tổng của một chuỗi và giới hạn của nó (math3:N1, Chương 15).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời. Bạn sẽ kiểm tra chúng trong chương.

1. Các vạch của hiđrô dồn lại về phía $\qty{364.6}{nm}$. Có vạch nào ở $\qty{350}{nm}$ không?
2. Electron bị liên kết chặt hơn trên một quỹ đạo nhỏ. Khi đó nó chuyển động nhanh hơn hay chậm hơn trên một quỹ đạo lớn?
3. Hiđrô ở nhiệt độ phòng cho ánh sáng nhìn thấy đi qua mà không có vạch tối nào. Vì sao nó không hấp thụ vạch đỏ của chính nó?
4. Ánh sáng của một vạch có một bước sóng trong không khí và một bước sóng khác trong chân không. Hai giá trị khác nhau ở chữ số thứ mấy của $\qty{656.28}{nm}$?
