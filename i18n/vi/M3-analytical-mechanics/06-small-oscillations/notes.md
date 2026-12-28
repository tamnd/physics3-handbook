---
title: Ghi chú
source: content/M3-analytical-mechanics/06-small-oscillations/notes.md
source_hash: "1063275e"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Lagrange xét các dao động nhỏ của một hệ vật bất kì trong phần thứ hai của cuốn *Méchanique analitique* [@lagrange1788, Phần 2]. Ông viết các độ lệch khỏi vị trí cân bằng theo những tọa độ phù hợp với các liên kết, giữ các số hạng bậc thấp nhất, và còn lại các phương trình tuyến tính với hệ số hằng. Đó là con đường của @sec:sml-linearize.
:::

::: note {for=history}
Cuốn *Theory of Sound* của Rayleigh đã cho chương này phần lớn ngôn ngữ của nó. Trong Chương IV, ông giải các dao động tự do của một hệ có $m$ tọa độ và tìm được $m$ dao động chuẩn, "mỗi dao động hoàn toàn độc lập với các dao động khác" [@rayleigh1877, §86]. Vì các chuyển động nhỏ tuân theo những phương trình tuyến tính với hệ số hằng, ông thấy ở đây "nền tảng cơ học của vị trí tối thượng của các dao động điều hòa". Trong mục tiếp theo, ông lưu ý rằng các chu kì là "những đại lượng nội tại của hệ", như nhau trong mọi hệ tọa độ, và ông định nghĩa các tọa độ chuẩn là những tọa độ trong đó cả hai dạng năng lượng đều là tổng các bình phương [@rayleigh1877, §87].
:::

::: note {for=history}
Ống của Tyndall là một công trình tỉ mỉ. Muối mỏ cho các tia nhiệt đi qua, trong khi thủy tinh sẽ chặn chúng lại, và pin nhiệt điện được nối với một điện kế mà kim của nó cho thấy lượng nhiệt đi qua [@tyndall1861, pp. 3-4]. Một lượng nhỏ axit cacbonic chặn lượng nhiệt nhiều gấp khoảng 150 lần ôxi, và ở áp suất của không khí thì gấp khoảng 100 lần [@tyndall1861, p. 27]. Ông nhận thấy các khí tạo từ một nguyên tố chặn nhiệt "ít hơn không thể so sánh" so với các khí tạo từ nhiều nguyên tố [@tyndall1861, p. 34]. @sec:sml-molecule cho biết lí do: một phân tử gồm hai nguyên tử giống nhau không làm dịch chuyển điện tích khi nó dao động.
:::

::: note {for=history}
Dao động co giãn đối xứng của CO$_2$ ở \qty{1333}{cm^-1} không phải là một vạch đơn. Trong phổ Raman, nó hiện ra thành hai vạch ở gần 1285 và \qty{1388}{cm^-1}, và giá trị ghi trong các bảng là trung bình của chúng [@shimanouchi1972]. Hai lần tần số dao động uốn là \qty{1334}{cm^-1}, gần như cùng tần số, nên hai chuyển động chia sẻ năng lượng với nhau và đẩy nhau ra xa. Fermi giải thích hiện tượng này năm 1931, và hiệu ứng mang tên ông [@fermi1931]. Đó là dấu hiệu cho thấy các số hạng bậc ba, mà @sec:sml-linearize đã bỏ đi, có thể quan trọng khi hai tần số ở gần nhau.
:::

::: note {for=history}
Năm 1894, Lionel Wilberforce ở Cambridge mô tả một lò xo xoắn ốc mang vật nặng, có chuyển động chuyển từ dao động nảy sang chuyển động quay rồi quay lại. Ông gắn vào quả nặng các cánh tay và đai ốc để chỉnh tần số của chuyển động quay cho khớp với tần số của dao động nảy [@wilberforce1894]. Bài thí nghiệm của @sec:sml-wilberforce-lab dùng một thanh ren với các đai ốc cho cùng mục đích đó.
:::

## Đi tiếp về đâu

Chương này viết hàm Lagrange gần vị trí cân bằng thành hai dạng toàn phương, tìm các mode từ $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$, và tách mọi trạng thái ban đầu thành các tọa độ chuẩn không liên kết với nhau. Nó đếm các dao động của một phân tử, tìm dao động uốn của CO$_2$ và các mode mà ánh sáng có thể kích thích. Nó tìm các mode không mà một phép đối xứng sinh ra. Nó theo dõi chuyển động bỏ chạy khỏi một vị trí cân bằng không phải là cực tiểu, và chỗ rẽ nhánh của vòng quay. Bài thí nghiệm của nó chỉnh khớp một con lắc Wilberforce và đo thời gian của phách. Chương 7 và Chương 8 chuyển sang vật rắn, nơi tenxơ quán tính đóng vai trò của ma trận khối lượng. Chương 14 cho số khối lượng tăng lên không giới hạn, và các mode của một chuỗi trở thành các sóng của một trường. Trong Q2, mỗi tọa độ chuẩn trở thành một dao động tử lượng tử, với các mức cách nhau $\hbar\omega_\alpha$, và B2 theo dõi dải dao động uốn qua không khí.

## Các sách khác

Taylor [@taylor2005, Chương 11] trình bày các dao động tử liên kết và các mode chuẩn với nhiều hệ được giải chi tiết, trong đó có con lắc kép. Goldstein, Poole và Safko [@goldstein2002classical, Chương 6] khai triển hàm Lagrange quanh vị trí cân bằng, dùng ma trận khối lượng làm trọng số, và tìm các mode của một phân tử ba nguyên tử thẳng hàng. Landau và Lifshitz [@landau1976, Mục 21, 23 và 24] trình bày dao động nhỏ và dao động của phân tử trong vài trang, cùng với cách đếm số mode. Herzberg [@herzberg1945] là công trình tổng quan kinh điển về các mode và phổ của các phân tử thực.
