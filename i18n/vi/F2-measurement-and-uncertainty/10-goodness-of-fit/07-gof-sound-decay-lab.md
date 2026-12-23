---
title: "Thực hành: một chiếc ly ngân vang"
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/07-gof-sound-decay-lab.md
source_hash: "c91899a0"
translator: agent
reviewed_by: ""
---

Gõ vào một chiếc ly rượu vang, nó ngân lên rồi tắt dần. Biên độ của âm giảm theo cùng một thừa số trong mỗi khoảng thời gian bằng nhau, nên mức âm tính bằng đêxiben giảm theo một đường thẳng. Một chiếc điện thoại ghi được mức âm đó mười lần mỗi giây. Một đường thẳng có khớp với bản ghi không, và nếu không, chỗ lệch nói gì với bạn về chiếc ly?

::: figure fig:gof-lab-setup {fig=f2-10-lab-setup width=1}
Bố trí của bài thực hành, không theo tỉ lệ. (a) Một chiếc ly rượu vang đứng trên một chiếc khăn gấp đặt trên bàn. Một cây bút chì gõ vào miệng ly. Một chiếc điện thoại nằm trên bàn cách ly khoảng 20 cm, micrô hướng về phía ly. (b) Phác họa bản ghi mà điện thoại hiển thị: mức âm tính bằng đêxiben theo thời gian, phẳng ở mức của căn phòng trước cú gõ, nhảy vọt khi gõ, rồi giảm theo một đường trông thẳng cho đến khi gặp lại mức của căn phòng.
:::

::: lab lab:gof-ringing-glass (Một chiếc ly ngân vang) {kind=home kit=phone}
*Mục tiêu.* Ghi mức âm của một chiếc ly đang ngân theo thời gian, khớp một đường thẳng với mức âm, và đánh giá phép khớp bằng $\chi^2$ và các phần dư. Tìm thời gian tắt dần của biên độ cùng độ bất định của nó.

*Dụng cụ.* Một điện thoại có ứng dụng ghi mức âm theo thời gian, chẳng hạn công cụ Audio Amplitude của phyphox [@staacks2018]. Một chiếc ly rượu vang có miệng mỏng. Một cây bút chì gỗ. Một chiếc khăn gấp. Một căn phòng yên tĩnh. Một điện thoại thứ hai hoặc một loa phát được một âm đều, cho bước 3.

*Các bước.*

1. Đặt ly đứng trên chiếc khăn gấp. Đặt điện thoại nằm trên bàn cách ly khoảng 20 cm, như ở @fig:gof-lab-setup.
2. Mở công cụ Audio Amplitude. Nó phân tích âm thanh theo từng khối 100 ms và báo một mức âm cho mỗi khối, tính bằng đêxiben [@staacks2018]. Điểm không của nó chưa được hiệu chuẩn, điều này không quan trọng ở đây: một phép hiệu chuẩn nhân biên độ với một hằng số, nên nó dịch mọi mức âm đi cùng một số đêxiben và giữ nguyên hệ số góc.
3. Phát một âm đều từ điện thoại thứ hai với độ to cỡ độ to của chiếc ly, trong 5 s. Ghi lại, và lấy độ lệch chuẩn thực nghiệm của các mức âm làm $u$ của một số đọc.
4. Ghi 2 s trong căn phòng yên tĩnh. Trung bình của các số đọc này là mức của căn phòng, tức mức nền.
5. Bắt đầu một bản ghi mới, gõ một lần vào miệng ly bằng thân bút chì, và giữ yên cho đến khi âm tắt hẳn, khoảng 5 s. Xuất bản ghi.
6. Đặt $t = 0$ tại khối đầu tiên sau khối to nhất. Giữ các số đọc cao hơn mức nền ít nhất 20 dB.
7. Khớp $L_p = A + Bt$ với các trọng số $1/u^2$. Tìm $\chi^2$, $\nu$ và xác suất có $\chi^2$ lớn hơn. Vẽ các phần dư theo $t$ và đếm các loạt dấu.
8. Tìm thời gian tắt dần từ hệ số góc, như dưới đây. Gõ thêm ba lần nữa và so sánh.

::: safety
Gõ nhẹ bằng gỗ, không bao giờ bằng kim loại, và giữ ly trên khăn. Một chiếc ly mỏng có thể nứt. Nếu ly nứt, hãy dừng lại, và nhặt các mảnh vỡ bằng một miếng vải, không bằng tay trần.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là mô phỏng, không phải đo thật. Chúng được tạo với thời gian tắt dần của biên độ $\tau = \qty{0.850}{s}$ và độ tản 0,40 dB ở mỗi số đọc. Căn phòng ở mức $-64$ dB và mức ban đầu là $-12$ dB, trên thang chưa hiệu chuẩn. Chiếc ly mô phỏng còn có một mode dao động thứ hai, với biên độ bằng 12 phần trăm biên độ của mode thứ nhất và tần số cao hơn 1,25 Hz. Các số đọc được làm tròn đến 0,1 dB:

| $t$ (s) | $+0{,}0$ | $+0{,}1$ | $+0{,}2$ | $+0{,}3$ | $+0{,}4$ | $+0{,}5$ | $+0{,}6$ | $+0{,}7$ | $+0{,}8$ | $+0{,}9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | $-11{,}0$ | $-12{,}0$ | $-14{,}3$ | $-15{,}9$ | $-16{,}9$ | $-18{,}1$ | $-17{,}5$ | $-17{,}1$ | $-20{,}2$ | $-20{,}7$ |
| 1 | $-22{,}5$ | $-24{,}5$ | $-25{,}1$ | $-25{,}8$ | $-26{,}5$ | $-26{,}1$ | $-27{,}4$ | $-28{,}4$ | $-30{,}0$ | $-32{,}4$ |
| 2 | $-33{,}1$ | $-34{,}3$ | $-34{,}2$ | $-35{,}1$ | $-35{,}5$ | $-37{,}1$ | $-38{,}3$ | $-40{,}6$ | $-42{,}1$ | $-41{,}9$ |
| 3 | $-42{,}1$ | $-42{,}7$ | $-43{,}7$ | $-45{,}0$ | $-46{,}9$ | $-48{,}5$ | $-50{,}0$ | $-50{,}8$ | $-50{,}1$ | $-51{,}0$ |
| 4 | $-51{,}7$ | $-52{,}2$ | $-55{,}4$ | $-55{,}9$ | $-57{,}0$ | $-57{,}6$ | | | | |

Thời điểm của một số đọc là thời điểm đầu hàng của nó cộng với đầu cột, nên số đọc ở 2,8 s là $-42{,}1$ dB.

*Mô hình.* Nếu biên độ của âm là $a(t) = a_0 e^{-t/\tau}$, thì mức âm của nó là
$$ L_p = 20 \log_{10}\frac{a}{a_\mathrm{ref}} = L_0 - \frac{20}{\ln 10}\,\frac{t}{\tau} , $$ {#eq:gof-level}
một đường thẳng có hệ số góc $B = -20/(\tau \ln 10)$. Vậy
$$ \tau = \frac{20}{|B| \ln 10} , \qquad \frac{u(\tau)}{\tau} = \frac{u(B)}{|B|} . $$ {#eq:gof-tau}
Giá trị tham chiếu $a_\mathrm{ref}$ chỉ dịch $L_0$, nên thang chưa hiệu chuẩn không ảnh hưởng đến $\tau$.

*Điểm cắt.* Căn phòng cộng công suất âm của nó vào công suất âm của chiếc ly. Ở 3,0 s, chiếc ly cao hơn mức nền $-64$ dB khoảng 21 dB, và căn phòng chỉ nâng mức âm thêm 0,03 dB. Ở 4,5 s, chiếc ly cao hơn mức nền khoảng 6 dB, và căn phòng cộng thêm khoảng 1 dB. Vì thế bản ghi cong phẳng ra ở cuối (@fig:gof-lab-level). Phép khớp giữ 31 số đọc từ 0 đến 3,0 s.

::: figure fig:gof-lab-level {fig=f2-10-lab-level width=1}
Bản ghi mô phỏng của chiếc ly ngân vang. (a) 46 mức âm từ 0 đến 4,5 s, tính bằng đêxiben trên thang chưa hiệu chuẩn, theo thời gian, với thanh sai số 0,40 dB. Đường khớp đi qua 31 điểm tô đặc từ 0 đến 3,0 s; 15 điểm rỗng sau 3,0 s phần lớn nằm trên đường này, cao hơn tới 1,9 dB. Một đường nét đứt đánh dấu mức của căn phòng ở $-64$ dB. (b) Các phần dư chuẩn hóa của 31 điểm được khớp theo thời gian. Chúng dao động trong khoảng từ $-3{,}4$ đến $+4{,}9$ theo một dạng sóng có các đỉnh gần 0,1; 0,7; 1,6; 2,4 và 3,0 s.
:::

Phép khớp có trọng số cho
$$ A = -11.83\ \mathrm{dB} , \quad u(A) = 0.14\ \mathrm{dB} , \quad B = -10.320\ \mathrm{dB/s} , \quad u(B) = 0.080\ \mathrm{dB/s} . $$
Khi đó $\chi^2 = 140{,}7$ với $\nu = 29$, khi bình phương rút gọn bằng 4,85 và tỉ số Birge bằng 2,20. Xác suất có một khi bình phương lớn cỡ này, nếu đường thẳng và $u$ đều đúng, là $1{,}3 \times 10^{-16}$. Có điều gì đó sai.

*Các phần dư.* @fig:gof-lab-level (b) chỉ ra lỗi. Các phần dư không tản ngẫu nhiên: chúng lên xuống theo một dạng sóng, các đỉnh cách nhau khoảng 0,8 s. Các dấu tạo thành 11 loạt trong khi kì vọng là 16,5, và xác suất có từ 11 loạt trở xuống là 0,033. Một sóng có chu kì 0,8 s là một phách ở $1/0{,}8 = 1{,}25$ Hz. Một chiếc ly thật không bao giờ tròn hoàn hảo, nên mode dao động chính của nó tách thành hai mode có tần số hơi khác nhau. Tổng của chúng to lên rồi nhỏ đi theo tần số hiệu. Đường thẳng là mô hình đúng cho sự tắt dần, nhưng không đúng cho toàn bộ âm.

*Thời gian tắt dần.* Với @eq:gof-tau, phép khớp cho $\tau = \qty{0.8417}{s}$ và $u(\tau) = \qty{0.0066}{s}$. Độ bất định $u$ đó giả định độ tản độc lập 0,40 dB quanh đường thẳng, điều mà các phần dư bác bỏ. Nhân với tỉ số Birge, như ở @sec:cmb-consistency, cho $u(\tau) = \qty{0.014}{s}$, nên $\tau = 0{,}842(14)$ s. Phép nhân này giả định rằng chỗ lệch tác động như một độ tản ngẫu nhiên thêm vào. Một sóng thì không ngẫu nhiên, nên $u$ sau khi nhân là một miếng vá thô, không phải một độ bất định đo được.

## So sánh và giới hạn

Phép mô phỏng dùng $\tau = \qty{0.850}{s}$. Kết quả khớp thấp hơn 0,0083 s, bằng 0,58 lần $u$ đã nhân và 1,3 lần $u$ chưa nhân. Cả hai đều hợp lí cho một lần ghi, nên một lần ghi không thể cho biết $u$ nào tốt hơn. Ba lần gõ nữa, như ở bước 8, cho một độ tản của $\tau$ đo trực tiếp độ tản ấy. Với một chiếc ly thật, hãy so $\tau$ giữa các lần gõ, và giữa các ly có hình dạng khác nhau.

Phép khớp dựa trên một mô hình, và mô hình có giới hạn:

- Phách. Một đường thẳng đi qua một số nguyên chu kì phách sẽ lấy trung bình triệt tiêu sóng, nên hệ số góc bị ảnh hưởng ít hơn mức các phần dư gợi ý. Một phép khớp từ 0 đến 2,4 s, ba chu kì, là một phép kiểm tra công bằng cho điều đó, và @exr:gof-glass-tau yêu cầu làm phép khớp này. Một phép khớp hàm $a_0 e^{-t/\tau}$ nhân với một phách, bằng một chương trình tìm cực tiểu của $\chi^2$, sẽ mô tả bản ghi mà không còn chỗ lệch nào.
- Hai tốc độ tắt dần. Nếu hai mode tắt dần với tốc độ khác nhau, mức âm không phải một đường thẳng mà là hai, nối với nhau tại một chỗ gãy. @exr:gof-knee cho thấy dạng phần dư mà nó để lại.
- Mức nền. Các số đọc gần mức nền làm bản ghi cong phẳng ra. Điểm cắt ở 20 dB trên mức nền giữ độ chệch đó dưới 0,05 dB.
- Các khối. Mỗi số đọc lấy trung bình 100 ms âm thanh, trong thời gian đó mức âm giảm khoảng 1 dB. Trung bình trên một khối giảm tuyến tính theo đêxiben thì gần với mức âm ở giữa khối. Vì vậy thời điểm của mỗi số đọc là điểm giữa khối của nó, điều này dịch $A$ nhưng không dịch $B$.

Một $\chi^2$ bằng 140 với 29 bậc tự do không phải là một bài thực hành thất bại. Đó là chiếc ly cho bạn biết rằng nó có hai mode, và đồ thị phần dư gọi tên phách giữa chúng.
