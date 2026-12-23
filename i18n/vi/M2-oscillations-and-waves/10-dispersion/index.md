---
title: Tán sắc
source: content/M2-oscillations-and-waves/10-dispersion/index.md
source_hash: "3ec5bef6"
translator: agent:m1ch13
reviewed_by: ""
---

::: figure fig:dsp-opening {fig=m2-10-opening width=1}
Hai hiệu ứng của cùng một sự thật: trên nước sâu, sóng dài chạy nhanh hơn sóng ngắn. (a) Các đỉnh sóng phía sau một con vịt bơi sang phải trên nước sâu, tính bằng cách dựng hình ở @sec:dsp-swell-wake. Hãy nhìn hình nêm chứa tất cả các đỉnh sóng: nửa góc của nó là $19{,}47^\circ$ và góc toàn phần khoảng $39^\circ$. (b) Chu kì của sóng lừng tại một phao theo thời gian kể từ một cơn bão cách $\qty{3000}{km}$ hoặc $\qty{6000}{km}$, tính từ vận tốc nhóm $gT/(4\pi)$ ở @sec:dsp-swell-wake. Đây không phải là một phép đo. Hãy nhìn thứ tự: các chu kì dài nhất đến trước.
:::

Hãy quan sát một con vịt trên mặt ao lặng. Phía sau nó, mặt nước tạo thành một hình chữ V gồm các đỉnh sóng cong, như ở @fig:dsp-opening (a). Đo góc của chữ V, bạn được khoảng $39^\circ$. Một chiếc xuồng cho cùng góc đó, một con tàu lớn ngoài biển khơi cũng vậy. Một con tàu nhanh hơn làm các đỉnh sóng cách xa nhau hơn, nhưng góc thì không đổi. Bây giờ hãy ra bãi biển vào một ngày lặng gió. Một cơn bão cách $\qty{3000}{km}$ đã tạo ra sóng của nhiều chu kì. Sóng có chu kì dài nhất, từ $\qty{20}{s}$ trở lên, đến trước, hơn hai ngày sau cơn bão. Sóng có chu kì ngắn hơn đến muộn hơn, như ở @fig:dsp-opening (b). Người lướt sóng đọc bản dự báo sóng lừng theo quy luật này.

Hai điều quan sát được này có chung một nguyên nhân. Trên nước sâu, tốc độ của một sóng phụ thuộc vào bước sóng của nó. Một môi trường có tính chất này thì có tán sắc. Một sợi dây căng, mà Chương 6 và Chương 7 đã nghiên cứu, không có tán sắc: sóng của mọi bước sóng đều chạy cùng một tốc độ $v$, nên một xung giữ nguyên hình dạng. Trên mặt nước, trên chuỗi hạt của Chương 5 và trên một dây đàn piano cứng, tốc độ phụ thuộc vào bước sóng. Khi đó một xung không giữ được hình dạng. Nó loe rộng ra, và các sóng dài và sóng ngắn trong nó tách khỏi nhau.

Tán sắc còn cho một sóng hai tốc độ. Một là tốc độ của từng đỉnh sóng. Hai là tốc độ của một nhóm đỉnh sóng, và đó là tốc độ truyền năng lượng và tín hiệu. @sec:dsp-phase-group tìm cả hai tốc độ từ hệ thức tán sắc $\omega(k)$. @sec:dsp-packets cộng nhiều sóng thành một bó sóng và tìm xem nó loe rộng nhanh đến đâu. @sec:dsp-stiff-string áp dụng các ý tưởng đó cho một dây cứng và cho âm thanh của đàn piano. @sec:dsp-water phát biểu hệ thức tán sắc của sóng nước. @sec:dsp-swell-wake dùng nó cho sóng lừng từ một cơn bão xa và cho vệt sóng sau một con vịt. Trong bài thực hành của @sec:dsp-ripple-lab, bạn đo tốc độ của các gợn sóng trong một khay thủy tinh theo bước sóng của chúng.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa vận tốc pha $\omega/k$ và vận tốc nhóm $\mathrm{d}\omega/\mathrm{d}k$ từ một hệ thức tán sắc, và tính chúng cho chuỗi hạt ($\qty{12.7}{m/s}$ và $\qty{10.0}{m/s}$ cho sóng dài $\qty{40}{cm}$ trên một sợi dây xâu đai ốc), cho một dây cứng và cho sóng nước ($\qty{15.6}{m/s}$ và $\qty{7.8}{m/s}$ cho sóng lừng chu kì $\qty{10}{s}$);
- suy ra vận tốc nhóm từ tổng của hai sóng có số sóng gần nhau, và từ một bó gồm nhiều sóng;
- giải thích vì sao một xung loe rộng ra trong một môi trường có tán sắc, và ước lượng tốc độ loe: một nhóm sóng lừng rộng $\qty{1}{km}$ tăng gấp đôi độ rộng trong khoảng $\qty{2.5}{h}$;
- dùng hệ thức của nước sâu $\omega^2 = gk$, mà tập M5 (Cơ học chất lưu) sẽ suy ra, để đọc sóng lừng của một cơn bão xa trong số liệu của phao: từ một cơn bão cách $\qty{3000}{km}$, sóng chu kì $\qty{20}{s}$ đến $\qty{53}{h}$ sau cơn bão và sóng $\qty{14}{s}$ đến muộn hơn khoảng $\qty{23}{h}$;
- đo tốc độ của các gợn sóng trên mặt nước theo bước sóng của chúng, và tìm tốc độ nhỏ nhất, khoảng $\qty{0.23}{m/s}$ ở bước sóng $\qty{1.7}{cm}$.

## Bạn đã sẵn sàng chưa?

1. Viết $\cos(11x) + \cos(9x)$ thành tích của hai côsin. Chương 4 đã dùng đẳng thức này cho hiện tượng phách.
2. Một sóng trên dây là $y = A\cos(\omega t - kx)$ với $k = \qty{2.0}{rad/m}$ và $\omega = \qty{6.0}{rad/s}$. Tìm bước sóng, chu kì và tốc độ của các đỉnh sóng. Sóng chạy ở Chương 7.
3. Tìm đạo hàm của $f(k) = \sqrt{k}$ tại $k = 4$, và ba số hạng đầu của chuỗi Taylor của $f$ quanh $k = 4$. Đọc math3:N1 về chuỗi Taylor.
4. Một đoạn âm ngắn kéo dài $\qty{0.010}{s}$. Dải tần số trong phổ của nó rộng khoảng bao nhiêu? Quy tắc về độ rộng của phổ ở Chương 9.

Các đáp án là $2\cos(10x)\cos x$; $\qty{3.14}{m}$, $\qty{1.05}{s}$ và $\qty{3.0}{m/s}$; $f'(4) = 1/4$ và $f(k) \approx 2 + (k - 4)/4 - (k - 4)^2/64$; khoảng $\qty{100}{Hz}$.

## Dự đoán

::: figure fig:dsp-predict {fig=m2-10-predict width=0.7}
Một nhóm sóng trên nước sâu chạy sang phải. Đỉnh sóng được đánh dấu ở lại giữa nhóm, chạy lên trước nhóm, hay tụt lại phía sau?
:::

Hãy nhìn @fig:dsp-predict. Một nhóm sóng ngắn chạy sang phải trên nước sâu. Bạn đưa mắt theo một đỉnh sóng ở giữa nhóm. Đỉnh sóng đó ở lại giữa nhóm, chạy lên phía trước của nhóm, hay tụt về phía sau? Hãy viết câu trả lời của bạn và một lí do trước khi đọc tiếp. @sec:dsp-phase-group cho câu trả lời.
