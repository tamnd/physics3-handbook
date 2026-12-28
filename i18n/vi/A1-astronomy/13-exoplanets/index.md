---
title: Hành tinh của những ngôi sao khác
source: content/A1-astronomy/13-exoplanets/index.md
source_hash: 0e22d889
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:exo-opening {fig=a1-13-opening width=1}
Trên: ánh sáng của sao HD 209458 trong 28 ngày, như vệ tinh TESS đã ghi lại, với hành tinh HD 209458 b đi qua trước nó cứ 3,52 ngày một lần. Dưới: mọi lần sụt được gập lên một chu kì. Mỗi chấm là trung bình của 30 phút dữ liệu. Dữ liệu: TESS, từ MAST [@ricker2015].
:::

Trong phần lớn lịch sử, không ai biết Mặt Trời có phải là ngôi sao duy nhất có hành tinh hay không. Các nhà triết học đã đoán suốt nhiều thế kỉ rằng các ngôi sao có những thế giới của riêng chúng. Thế nhưng một hành tinh chỉ sáng nhờ ánh sáng mà nó phản xạ, và nó nằm sát một ngôi sao sáng hơn nó cả tỉ lần. Cho đến năm 1992, chưa có hành tinh nào của một ngôi sao khác được xác nhận.

Nay đã biết hơn 6000 hành tinh như thế. Gần như chưa hành tinh nào được thấy như một chấm sáng. Người ta tìm ra chúng qua những gì chúng gây ra cho ngôi sao của mình. Một hành tinh kéo ngôi sao của nó đi trên một vòng tròn nhỏ, và các vạch phổ của ngôi sao đung đưa qua lại. Một hành tinh đi ngang trước mặt ngôi sao của nó che đi một chút ánh sáng, như ở @fig:exo-opening. Câu hỏi của chương này là: làm sao tìm được một hành tinh mà bạn không nhìn thấy?

@sec:exo-wobble cân một hành tinh từ sự lắc lư của ngôi sao của nó. @sec:exo-transits đo kích thước của nó từ chỗ sụt của ánh sáng. @sec:exo-other-methods thêm những cách khác: đo thời điểm của một sao xung, ảnh chụp trực tiếp và sự bẻ cong ánh sáng bởi lực hấp dẫn. @sec:exo-census đọc cuộc điều tra mọi hành tinh đã biết, cùng các thiên lệch của mỗi phương pháp. @sec:exo-habitable hỏi những hành tinh nào có thể giữ nước lỏng, và một dấu hiệu của sự sống sẽ trông ra sao. Bài thực hành tạo một lần đi qua trên bàn, rồi tìm kích thước của HD 209458 b từ dữ liệu của TESS.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích sự lắc lư của một ngôi sao quanh khối tâm chung với hành tinh của nó, và tìm khối lượng tối thiểu của hành tinh từ đường cong vận tốc;
- giải thích một lần đi qua, và tìm bán kính của hành tinh từ độ sâu, cùng kích thước quỹ đạo từ chu kì;
- kể tên các phương pháp khác (đo thời điểm, chụp ảnh, vi thấu kính, đo vị trí sao) và nói mỗi phương pháp tìm tốt nhất loại hành tinh nào;
- đọc cuộc điều tra của Kho lưu trữ Ngoại hành tinh NASA cùng các thiên lệch của nó, và nói vì sao Sao Mộc nóng được tìm thấy trước;
- tính nhiệt độ cân bằng của một hành tinh, và các biên của vùng ở được của một ngôi sao;
- tạo một lần đi qua trên bàn với một ngọn đèn và một quả bóng, và tìm bán kính của một hành tinh từ một đường cong ánh sáng TESS.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật thứ ba của Kepler và khối tâm của một hệ đôi ở Chương 8. Nó cũng dùng hiệu ứng Doppler ở Chương 5 và độ trưng của một ngôi sao ở Chương 7. Hãy thử các câu hỏi, và nếu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:exo-ready
1. Một hành tinh quay quanh một ngôi sao 2 lần khối lượng Mặt Trời ở khoảng cách $\qty{1}{au}$. Tìm chu kì của nó theo năm. (@eq:hrd-third-law)
2. Một vạch có bước sóng nghỉ $\qty{656.28}{nm}$ được thấy dài hơn $\qty{0.0010}{nm}$. Ngôi sao rời xa ta nhanh đến đâu? (@eq:spc-radial-velocity)
3. Hai ngôi sao 2 và 1 lần khối lượng Mặt Trời quay quanh nhau, cách nhau $\qty{9}{au}$. Ngôi sao nặng hơn cách khối tâm của chúng bao xa? (@eq:hrd-orbit-ratio)
4. Một ngôi sao có bán kính bằng một nửa Mặt Trời và nhiệt độ $\qty{4000}{K}$. Tìm độ trưng của nó theo đơn vị $L_\odot$, với $T_\odot = \qty{5772}{K}$. (@eq:str-luminosity-radius)
5. Trái Đất nhận $\qty{1361}{W/m^2}$ từ Mặt Trời. Sao Hỏa, ở $\qty{1.52}{au}$, nhận bao nhiêu? (@eq:tel-inverse-square)
:::

## Dự đoán

Trước khi đọc tiếp, hãy đoán thử. Một hành tinh cỡ Sao Mộc đi ngang trước mặt một ngôi sao giống Mặt Trời, như ở @fig:exo-predict. Ngôi sao mờ đi bao nhiêu: một nửa, một phần mười, một phần trăm hay một phần mười nghìn? Còn một hành tinh cỡ Trái Đất thì sao? Hãy ghi lại các dự đoán của bạn. @sec:exo-transits cho câu trả lời.

::: figure fig:exo-predict {fig=a1-13-predict width=0.8}
Một hành tinh đi qua trước ngôi sao của nó. Nó che bao nhiêu ánh sáng của ngôi sao? Hãy đoán trước khi đọc tiếp.
:::
