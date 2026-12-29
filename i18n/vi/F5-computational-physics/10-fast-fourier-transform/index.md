---
title: Biến đổi Fourier nhanh
source: content/F5-computational-physics/10-fast-fourier-transform/index.md
source_hash: "807854da"
translator: agent
reviewed_by: ""
---

::: figure fig:fft-opening {fig=f5-10-opening width=1}
Mô hình dây La buông của đàn guitar, 110 Hz, được gảy ở một phần năm chiều dài. Âm thành phần $n$ bắt đầu với biên độ $\sin(n\pi/5)/n^2$, so với âm thứ nhất, và tắt dần trong $1{,}2/n$ s. (a) 40 ms đầu của âm thanh, lấy mẫu ở 48 kHz. (b) Phổ của nó, tính từ 32768 mẫu đầu, tức 0,68 s, với cửa sổ Hann của @sec:fft-sampling, theo đêxiben dưới âm thành phần thứ nhất. Các đỉnh nằm ở những bội nguyên của 110 Hz. Đỉnh thứ năm và thứ mười vắng mặt, vì dây được gảy đúng ở một nút của chúng.
:::

Gảy dây La buông của đàn guitar, nó phát ra một nốt 110 Hz. Âm thanh ấy không phải là một hàm sin. Dây dao động theo mode thứ nhất, 110 lần mỗi giây, đồng thời theo mode thứ hai ở 220 Hz, mode thứ ba ở 330 Hz, và cứ thế. Mỗi mode là một *âm thành phần* của nốt, và tai nghe hỗn hợp của chúng thành màu âm của đàn guitar. Hình (a) của @fig:fft-opening vẽ âm thanh của một dây mô hình. Nó gần như lặp lại sau mỗi 9,1 ms, chu kì của 110 Hz, nhưng trong mỗi chu kì nó tăng nhanh rồi giảm chậm, điều mà không một hàm sin đơn lẻ nào làm được.

Những âm thành phần nào có trong âm thanh, và mỗi âm mạnh bao nhiêu? Hình (b) trả lời. Nó tách âm thanh thành các hàm sin và vẽ độ lớn của mỗi hàm theo tần số của nó. Các đỉnh nằm ở 110, 220, 330 Hz và cao hơn nữa. Âm thành phần thứ năm, ở 550 Hz, vắng mặt, và âm thứ mười cũng vậy. Dây mô hình được gảy ở một phần năm chiều dài. Mode thứ năm có một nút ở đó, nên cú gảy không kích thích nó. Thomas Young đã chỉ ra điều này năm 1800 [@young1800], và người chơi guitar gảy gần ngựa đàn hay gần giữa dây chính là dùng nó để đổi màu âm.

Phép tách ấy là một biến đổi Fourier. Chương 14 của Tập F3 đã viết một hàm tuần hoàn thành tổng các hàm sin, với một tích phân cho mỗi hệ số. Nhưng một bản ghi không phải là một hàm. Nó là một danh sách các con số, 48000 số mỗi giây từ micrô của một chiếc điện thoại. Tích phân trở thành một tổng theo các mẫu, gọi là *biến đổi Fourier rời rạc*. Với $N$ mẫu, nó cho $N$ số, và nếu tính từng số hạng thì nó tốn $N^2$ phép nhân. Một ứng dụng lên dây đàn có thể lấy 4096 mẫu mỗi lần. Đó là 17 triệu phép nhân, mà ứng dụng cần một câu trả lời mới nhiều lần mỗi giây.

Ứng dụng lên dây dùng một cách tốt hơn. Năm 1965, James Cooley và John Tukey công bố một thuật toán cho cùng $N$ số ấy trong khoảng $N\log_2 N$ bước [@cooley1965]. Gauss đã tìm ra ý tưởng này năm 1805, khi khớp quỹ đạo của các tiểu hành tinh, nhưng không công bố [@heideman1984]. Với 4096 mẫu, chương trình của chương này mất 0,26 s nếu tính theo tổng và 0,2 ms nếu dùng thuật toán nhanh. Vậy chương này hỏi: những nốt nào có trong một âm thanh, và làm sao một chiếc điện thoại tìm ra chúng trong một phần nghìn giây?

@sec:fft-dft lấy mẫu các hàm sin, viết phép biến đổi và phép biến đổi ngược, và tìm tần số của từng số trong $N$ số. @sec:fft-fast chia các mẫu thành mẫu chẵn và mẫu lẻ, và dựng thuật toán nhanh từ chỉ một ý tưởng đó. @sec:fft-sampling hỏi các mẫu có thể cho thấy gì: một hàm sin nhanh đến đâu thì bắt đầu giả làm một hàm sin chậm, và vì sao một âm đơn nằm giữa hai tần số của phép biến đổi lại nhoè ra trên nhiều tần số.

## Mục tiêu

Sau chương này, bạn có thể:

- viết biến đổi Fourier rời rạc của $N$ mẫu và phép biến đổi ngược của nó, và tính cả hai bằng tổng trực tiếp;
- cho biết tần số của từng số của phép biến đổi từ tần số lấy mẫu và số mẫu;
- suy ra biến đổi Fourier nhanh cơ số 2 từ việc chia thành mẫu chẵn và mẫu lẻ, và nói vì sao nó tốn $N\log_2 N$;
- viết phép biến đổi nhanh tại chỗ, với các phép bướm và thứ tự bit đảo ngược;
- kiểm tra một phép biến đổi nhanh với tổng trực tiếp và với đẳng thức Parseval;
- tìm tần số chồng phổ của một hàm sin cao hơn một nửa tần số lấy mẫu;
- nói vì sao một âm đơn nằm giữa hai ô rò rỉ sang nhiều ô, và cửa sổ Hann làm gì với điều đó;
- phân biệt khoảng cách giữa các ô với độ phân giải, và nói việc thêm số 0 mang lại gì và không mang lại gì.

## Bạn đã sẵn sàng chưa?

Chương này dùng số phức và $e^{i\theta} = \cos\theta + i\sin\theta$ (Chương 1 của Tập F3), chuỗi Fourier của Chương 14 của Tập F3, và tổng của một cấp số nhân. Hãy thử trả lời các câu hỏi sau.

::: check chk:fft-ready
1. Viết $\cos\theta$ và $\sin\theta$ theo $e^{i\theta}$ và $e^{-i\theta}$.
2. Tìm $e^{-2\pi i k/4}$ với $k = 0$, 1, 2 và 3. Vẽ bốn số ấy trên mặt phẳng phức.
3. Tính tổng $1 + z + z^2 + \dots + z^{N-1}$ với $z \ne 1$.
4. Với $N = 1024$, $\log_2 N$ nằm vừa trong $N$ bao nhiêu lần?
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. (1) Một chiếc điện thoại ghi âm trong 1 s ở 48 kHz. Hai tần số phải cách nhau bao xa thì phép biến đổi của nó mới còn phân biệt được: khoảng 1 Hz, khoảng 0,01 Hz, hay khoảng 24 kHz? (2) Một hàm sin 30 kHz được ghi ở 48 kHz. Nó hiện ra ở tần số nào trong phép biến đổi? (3) Một bản ghi 4096 mẫu ở 48 kHz, tức 0,085 s, được thêm số 0 cho dài gấp 16 lần. Bây giờ phép biến đổi có tách được hai âm đơn cách nhau 6 Hz không? @sec:fft-dft và @sec:fft-sampling sẽ cho câu trả lời, và @exr:fft-predict-check đề nghị bạn kiểm tra lại dự đoán của mình.
