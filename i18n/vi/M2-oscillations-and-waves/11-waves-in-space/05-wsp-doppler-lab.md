---
title: "Thực hành: một điện thoại trên sợi dây"
source: content/M2-oscillations-and-waves/11-waves-in-space/05-wsp-doppler-lab.md
source_hash: "d7313b87"
translator: agent:m1ch13
reviewed_by: ""
---

Một chiếc ô tô chạy $\qty{30}{m/s}$ nâng cao độ tiếng còi của nó lên khoảng 10 phần trăm khi nó đang tiến về phía bạn. Bạn không thể lái ô tô với tốc độ đã biết qua một micro trong bếp nhà mình, nhưng bạn có thể buộc một chiếc điện thoại vào sợi dây rồi quay nó. Trong bài thực hành này, một điện thoại phát một âm đều trong khi nó chuyển động trên một đường tròn quanh bạn, và một điện thoại thứ hai ghi âm đó từ cách vài mét. Độ dịch cho tốc độ của điện thoại, theo @eq:wsp-doppler. Một thước dây và một đồng hồ bấm giây cho cùng tốc độ đó từ kích thước của đường tròn và thời gian của một vòng. So sánh hai con số, ta kiểm tra được công thức. Các bảng và đồ thị của bài thực hành này là số đọc mô phỏng, không phải một phép đo.

::: lab lab:wsp-doppler-swing (Một điện thoại trên sợi dây) {kind=home kit=phone}
*Mục tiêu.* Đo tần số lớn nhất và nhỏ nhất mà một điện thoại đứng yên nghe được từ một điện thoại chuyển động trên một đường tròn. Tìm tốc độ $u_\mathrm{D}$ của điện thoại chuyển động từ độ dịch, và so sánh nó với tốc độ $u_\mathrm{circ} = 2\pi r/T$ suy ra từ bán kính $r$ của đường tròn và chu kì $T$.

*Dụng cụ.* Hai điện thoại có ứng dụng miễn phí [phyphox]{.idx}. Một túi đựng điện thoại có đệm, đóng bằng khóa kéo. Khoảng $\qty{1.2}{m}$ dây bền, ví dụ dây nylon bện chịu được $\qty{20}{kg}$ trở lên. Một thước dây. Một nhiệt kế, hoặc nhiệt độ từ bản tin thời tiết. Một cái hộp hoặc một cái ghế đẩu. Một người giúp có đồng hồ bấm giây, ví dụ một điện thoại thứ ba. Một khoảng trống ngoài trời, như một bãi cỏ, rộng ít nhất $\qty{8}{m}$.

*Bố trí.* @fig:wsp-lab-setup vẽ cách bố trí theo đúng tỉ lệ.

1. Buộc chặt sợi dây vào quai của túi. Thử nút buộc: treo một túi nặng $\qty{5}{kg}$ vào dây trong một phút. Trong bài thực hành, dây kéo với lực khoảng $\qty{10}{N}$, bằng trọng lượng của $\qty{1}{kg}$, nên phép thử có độ dư gấp năm lần.
2. Trên điện thoại A, mở bộ phát âm của phyphox và đặt nó ở $\qty{4000}{Hz}$, với âm lượng mà bạn nghe rõ từ cách $\qty{4}{m}$ nhưng không to hơn tiếng nói chuyện bình thường. Cho điện thoại A vào túi và đóng lại.
3. Đánh dấu chỗ bạn sẽ đứng. Đặt cái hộp cách dấu $D = \qty{4.0}{m}$ và đặt điện thoại B lên hộp, với micro hướng về phía dấu. Trên điện thoại B, mở một thí nghiệm cho thấy tần số của âm to nhất theo thời gian, ví dụ thí nghiệm Doppler của phyphox.
4. Cầm đầu dây bằng cả hai tay, hai tay duỗi thẳng ra phía trước. Khi bạn xoay tại chỗ, hai tay và sợi dây tạo thành một đường gần như thẳng từ trục của cơ thể bạn. Đo độ dài $\ell$ của đường này. Nó là khoảng cách từ xương ức tới hai bàn tay, cộng $\qty{0.10}{m}$ từ xương ức tới trục của cơ thể, cộng đoạn dây từ hai bàn tay tới giữa túi. Nên chọn $\ell$ vào khoảng $\qty{1.5}{m}$. Ước lượng của bạn về vị trí trục chính xác tới khoảng $\qty{5}{cm}$.
5. Đọc nhiệt độ $\theta$ của không khí. Tốc độ âm trong không khí khô là $\qty{331}{m/s}$ ở $\qty{0}{°C}$ và tăng thêm $\qty{0.60}{m/s}$ cho mỗi độ [@cramer1993], nên $v = \qty{340}{m/s}$ ở $\qty{15}{°C}$. Một sai số 2 độ làm $v$ thay đổi $\qty{1.2}{m/s}$.

::: figure fig:wsp-lab-setup {fig=m2-11-lab-setup width=1.0}
Cách bố trí, theo đúng tỉ lệ, cho một người cao $\qty{1.75}{m}$ quay một vòng trong $\qty{1.46}{s}$. (a) Nhìn từ trên. Hai đường nét đứt từ điện thoại ghi âm L tiếp xúc với đường tròn. Tại hai điểm này, điện thoại trên dây chuyển động thẳng về phía L hoặc thẳng ra xa L. (b) Nhìn từ bên cạnh. Hai tay và sợi dây tạo thành một đường dài $\ell$ dưới phương ngang một góc $\theta_\mathrm{c}$. Bạn quay càng nhanh, $\theta_\mathrm{c}$ càng nhỏ.
:::

*Cách làm.*

1. Đặt hai điện thoại cạnh nhau và dùng điện thoại B ghi âm của điện thoại A trong $\qty{10}{s}$. Đọc tần số $f$. Đồng hồ của hai điện thoại khác nhau một chút, nên $f$ thường lệch khỏi $\qty{4000}{Hz}$ vài phần mười hertz.
2. Cho điện thoại A vào túi. Bắt đầu ghi trên điện thoại B. Đứng lên dấu và cầm dây như ở bước 4 của phần bố trí. Xoay tại chỗ, lúc đầu chậm, cho tới khi túi chuyển động trên một đường tròn đều thấp hơn đầu bạn.
3. Khi các vòng quay đã đều, người giúp bấm giờ mười vòng bằng đồng hồ bấm giây. Quay tổng cộng khoảng mười lăm vòng, rồi chậm lại và dừng. Nghỉ cho tới khi bạn hết chóng mặt.
4. Làm thêm hai lần đo, một lần chậm hơn và một lần nhanh hơn. Giữ các vòng quay đều trong mỗi lần đo.
5. Trên đồ thị của mỗi lần đo, tìm phần đều. Đọc năm giá trị lớn nhất $f'_\mathrm{max}$ và năm giá trị nhỏ nhất $f'_\mathrm{min}$, mỗi loại một giá trị từ mỗi vòng.

*Xử lí số liệu.* Trong mỗi vòng, điện thoại chuyển động một lần thẳng về phía L và một lần thẳng ra xa L, tại hai điểm của @fig:wsp-lab-setup (a). Điều này đúng với mọi $D$ lớn hơn $r$. Tại hai điểm này, toàn bộ tốc độ $u$ của điện thoại nằm dọc theo đường ngắm, và L đứng yên, nên @eq:wsp-doppler với $v_\mathrm{obs} = 0$ cho $f'_\mathrm{max} = f v/(v - u)$ và $f'_\mathrm{min} = f v/(v + u)$. Lấy nghịch đảo cả hai: $1/f'_\mathrm{min} - 1/f'_\mathrm{max} = 2u/(fv)$ và $1/f'_\mathrm{min} + 1/f'_\mathrm{max} = 2/f$. Chia đẳng thức thứ nhất cho đẳng thức thứ hai, và giải đẳng thức thứ hai theo $f$:
$$ u_\mathrm{D} = v\,\frac{f'_\mathrm{max} - f'_\mathrm{min}}{f'_\mathrm{max} + f'_\mathrm{min}}, \qquad f = \frac{2f'_\mathrm{max}f'_\mathrm{min}}{f'_\mathrm{max} + f'_\mathrm{min}}. $$ {#eq:wsp-lab-speed}
Công thức thứ nhất không cần $f$. Công thức thứ hai là một phép thử: nó phải cho âm của bước 1 trong phần cách làm.

Bán kính của đường tròn không phải là $\ell$, vì sợi dây chúc xuống dưới phương ngang. Lực kéo $F_\mathrm{T}$ của dây đỡ trọng lượng $mg$ của điện thoại và cho nó gia tốc $\omega^2 r$ hướng vào trục, với $\omega = 2\pi/T$ và $r = \ell\cos\theta_\mathrm{c}$. Vậy $F_\mathrm{T}\sin\theta_\mathrm{c} = mg$ và $F_\mathrm{T}\cos\theta_\mathrm{c} = m\omega^2\ell\cos\theta_\mathrm{c}$. Phương trình thứ hai cho $F_\mathrm{T} = m\omega^2\ell$, rồi phương trình thứ nhất cho
$$ \sin\theta_\mathrm{c} = \frac{gT^2}{4\pi^2\ell}, \qquad u_\mathrm{circ} = \frac{2\pi\ell\cos\theta_\mathrm{c}}{T}. $$ {#eq:wsp-lab-circle}
Ở đây $\theta_\mathrm{c}$, $u_\mathrm{D}$ và $u_\mathrm{circ}$ chỉ dùng trong bài thực hành này. Mô hình coi hai tay và sợi dây là một đường thẳng từ trục, và bỏ qua khối lượng của hai tay và lực cản của không khí lên túi.

1. Với mỗi lần đo, tìm trung bình của năm giá trị $f'_\mathrm{max}$ và của năm giá trị $f'_\mathrm{min}$, và độ bất định của mỗi trung bình: độ lệch chuẩn của năm giá trị chia cho $\sqrt{5}$.
2. Tìm $u_\mathrm{D}$ và $f$ từ @eq:wsp-lab-speed. So sánh $f$ với bước 1 của phần cách làm.
3. Tìm $T$ từ thời gian của mười vòng, rồi $\theta_\mathrm{c}$, $r$ và $u_\mathrm{circ}$ từ @eq:wsp-lab-circle.
4. Tìm độ bất định của $u_\mathrm{circ}$ từ $\qty{5}{cm}$ trên $\ell$ và $\qty{0.2}{s}$ trên thời gian của mười vòng, và độ bất định của $u_\mathrm{D}$ từ các trung bình và từ $v$.
5. Vẽ $u_\mathrm{D}$ theo $u_\mathrm{circ}$ cho ba lần đo, cùng với đường thẳng $u_\mathrm{D} = u_\mathrm{circ}$.

*Số đọc mô phỏng.* Hai bảng cho số đọc mô phỏng của ba lần đo, không phải một phép đo. Chúng được tính từ mô hình của phần xử lí số liệu với $\ell = \qty{1.50}{m}$, $D = \qty{4.0}{m}$, $v = \qty{340}{m/s}$ và một âm $\qty{4000.6}{Hz}$. Một sai số ngẫu nhiên $\qty{0.15}{s}$ được cộng vào mỗi thời gian của mười vòng, và một sai số $\qty{1.5}{Hz}$ vào mỗi tần số. Hãy tự làm các lần đo và dùng số liệu của chính bạn. Khi hai điện thoại đặt cạnh nhau, điện thoại B đọc được $f = \qty{4000.6}{Hz}$.

| Lần đo | mười vòng (s) | $f'_\mathrm{max}$ (Hz) | $f'_\mathrm{min}$ (Hz) |
| --- | --- | --- | --- |
| 1 | 17,8 | 4054; 4055; 4052; 4051; 4053 | 3950; 3951; 3947; 3947; 3950 |
| 2 | 14,6 | 4076; 4075; 4073; 4073; 4077 | 3930; 3929; 3928; 3930; 3930 |
| 3 | 11,9 | 4092; 4093; 4093; 4094; 4093 | 3910; 3914; 3911; 3913; 3911 |

@fig:wsp-lab-spectrogram cho [phổ đồ]{.idx} mà điện thoại B sẽ hiện trong lần đo 2. Mỗi cột là phổ của một đoạn âm ngắn, và dải đậm là âm phát ra. @fig:wsp-lab-trace cho cùng lần đo đó như ứng dụng hiện: một tần số sau mỗi $\qty{0.04}{s}$. Tần số lên xuống một lần trong mỗi vòng. Trên đường cong của mô hình, sự giảm từ $f'_\mathrm{max}$ xuống $f'_\mathrm{min}$ mất $\qty{0.56}{s}$ còn sự tăng mất $\qty{0.90}{s}$, cộng lại bằng chu kì $T = \qty{1.46}{s}$ của bảng. Sau điểm của $f'_\mathrm{max}$, điện thoại đi qua phía gần của đường tròn, nơi đường ngắm quay nhanh. Sau điểm của $f'_\mathrm{min}$, nó đi qua phía xa, nơi đường ngắm quay chậm.

::: figure fig:wsp-lab-spectrogram {fig=m2-11-lab-spectrogram width=1.0}
Phổ đồ của lần đo 2, tính từ một âm mô phỏng, không phải ghi âm thật. Càng đậm càng to, theo các bậc 6 dB. Các đường nét đứt là tần số lớn nhất và nhỏ nhất của mô hình và âm $f$. Dải rộng vì mỗi cột dùng $\qty{0.128}{s}$ âm.
:::

::: figure fig:wsp-lab-trace {fig=m2-11-lab-trace width=1.0 interactive=wsp-swing-doppler}
Tần số theo thời gian trong lần đo 2, như ứng dụng hiện: số đọc mô phỏng, không phải một phép đo. Đường cong là mô hình với tốc độ $u_\mathrm{D}$ từ độ dịch và chu kì từ phép đếm. Hãy nhìn hình dạng: tần số giảm nhanh hơn khi nó tăng.
:::

Phần xử lí số liệu cho bảng sau.

| Lần đo | $T$ (s) | $\theta_\mathrm{c}$ | $r$ (m) | $u_\mathrm{circ}$ (m/s) | $f'_\mathrm{max}$ (Hz) | $f'_\mathrm{min}$ (Hz) | $f$ (Hz) | $u_\mathrm{D}$ (m/s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1,78 | $31{,}7^\circ$ | 1,28 | 4,51(23) | 4053,0(7) | 3949,0(8) | 4000,3 | 4,42(5) |
| 2 | 1,46 | $20{,}7^\circ$ | 1,40 | 6,04(25) | 4074,8(8) | 3929,4(4) | 4000,8 | 6,18(4) |
| 3 | 1,19 | $13{,}6^\circ$ | 1,46 | 7,70(31) | 4093,0(3) | 3911,8(7) | 4000,3 | 7,70(4) |

Giá trị $f$ từ mỗi lần đo nằm trong khoảng $\qty{0.3}{Hz}$ quanh số đọc khi đứng yên, $\qty{4000.6}{Hz}$. @fig:wsp-lab-speeds vẽ $u_\mathrm{D}$ theo $u_\mathrm{circ}$. Hai tốc độ khớp nhau trong phạm vi độ bất định của $u_\mathrm{circ}$ ở mỗi lần đo: hiệu của chúng là $\qty{-0.09}{m/s}$, $\qty{0.14}{m/s}$ và $\qty{0.00}{m/s}$. Trung bình của ba tỉ số $u_\mathrm{D}/u_\mathrm{circ}$ là 1,00.

::: figure fig:wsp-lab-speeds {fig=m2-11-lab-speeds width=0.6}
Tốc độ suy ra từ độ dịch theo tốc độ suy ra từ đường tròn, cho ba lần đo của số đọc mô phỏng, không phải một phép đo. Đường nét đứt là $u_\mathrm{D} = u_\mathrm{circ}$. Hãy so sánh các thanh sai số: độ dịch cho tốc độ chính xác hơn năm lần so với thước dây và đồng hồ bấm giây.
:::

Độ dịch là phép đo tốt hơn. Độ bất định của $u_\mathrm{D}$ nhỏ hơn 1 phần trăm. Nó do độ tản mát của các số đọc và, ở mức ít hơn một chút, do nhiệt độ. Độ bất định của $u_\mathrm{circ}$ là 4 đến 5 phần trăm, và chủ yếu do $\ell$: không ai biết chính xác trục của một cơ thể đang xoay nằm ở đâu. Hiệu chỉnh cho góc của sợi dây không nhỏ. Ở lần đo 1, nó làm $r$ nhỏ hơn $\ell$ 15 phần trăm. Nếu bỏ qua nó, $u_\mathrm{circ}$ sẽ lệch khỏi $u_\mathrm{D}$ nhiều hơn hẳn độ bất định của nó. Bản thân tốc độ âm là một phép thử theo kiểu khác: nếu bạn coi $u_\mathrm{circ}$ là đã biết, các số đọc đó cho $v$, nhưng chỉ chính xác tới 4 hay 5 phần trăm.

*Số liệu của bạn.* Lập hai bảng và vẽ đồ thị. Nếu các giá trị $f'_\mathrm{max}$ trong một lần đo tản mát quá khoảng $\qty{5}{Hz}$, các vòng quay của bạn chưa đều: hãy đọc các giá trị từ một phần của đồ thị nơi các đỉnh có cùng độ cao. Nếu đồ thị có hai dải, hoặc nhảy giữa hai giá trị, một bức tường hay một chiếc ô tô gần bạn phản xạ âm: hãy ra một chỗ trống trải hơn. Nếu $u_\mathrm{D}$ nhỏ hơn $u_\mathrm{circ}$ ở mọi lần đo, hãy kiểm tra độ cao của điện thoại B. Một điện thoại ở cao hơn hay thấp hơn nhiều so với đường tròn chỉ thấy một phần của mỗi vận tốc dọc theo đường ngắm của nó.

*Một điện thoại.* Nếu chỉ có một điện thoại, hãy đổi vai trò của hai bên. Đặt một cái loa nhỏ lên hộp với âm $\qty{4000}{Hz}$, và cho điện thoại ghi âm vào túi. Bây giờ người quan sát chuyển động còn nguồn đứng yên. @exr:wsp-lab-one-phone cho thấy @eq:wsp-lab-speed vẫn cho tốc độ, và khi đó $f$ là trung bình cộng của $f'_\mathrm{max}$ và $f'_\mathrm{min}$.

::: safety
Thử dây và nút buộc trước mỗi buổi, và dùng túi có khóa. Chỉ xoay ngoài trời, trên nền phẳng không có gì gây vấp, và giữ túi thấp hơn đầu bạn. Giữ người khác, điện thoại B và cái hộp cách bạn hơn hai lần $\ell$, tức ít nhất $\qty{3}{m}$. Dừng ngay nếu bạn thấy chóng mặt, và nghỉ giữa các lần đo. Giữ âm nhỏ hơn độ to của tiếng nói chuyện bình thường.
:::
:::
