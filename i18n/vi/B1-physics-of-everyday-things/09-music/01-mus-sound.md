---
title: Âm thanh
source: content/B1-physics-of-everyday-things/09-music/01-mus-sound.md
source_hash: "ba12e0cb"
translator: agent
reviewed_by: ""
---

Hãy ngân một nốt trầm với các ngón tay đặt lên cổ họng, và bạn thấy một sự rung. Đặt các ngón tay đó lên màng loa đang phát nhạc, và bạn thấy cùng một kiểu rung. Vỗ tay trước một bức tường cao ở bên kia cánh đồng, và tiếng vỗ quay lại sau một lúc như một tiếng vọng. Có cái gì đó rời tay bạn, băng qua cánh đồng, dội vào tường và quay về. Cái gì đã đi như thế, nếu không khí của cánh đồng vẫn đứng yên tại chỗ?

## Một sóng áp suất

Màng loa chuyển động tới rồi lui. Khi tiến tới, nó ép lớp không khí phía trước, và áp suất ở đó tăng lên một chút. Lớp đó đẩy lớp kế tiếp, lớp kế tiếp lại đẩy lớp sau nữa. Khi màng lùi lại, nó để lại một lớp không khí có áp suất thấp hơn áp suất trong phòng một chút. Vậy một dãy xen kẽ các vùng áp suất cao và thấp chạy ra từ màng loa. Mỗi lớp không khí chỉ dao động qua lại quanh chỗ của nó. Dãy xen kẽ này là một sóng âm, và @fig:mus-wave cho thấy nó tại một thời điểm.

::: figure fig:mus-wave {fig=b1-09-wave width=1}
Một sóng âm tại một thời điểm. Trên: các lớp không khí, dồn lại ở chỗ áp suất cao và giãn ra ở chỗ áp suất thấp. Giữa: độ lệch của áp suất so với áp suất trong phòng dọc theo sóng. Dưới: độ dời của mỗi lớp khỏi chỗ đứng yên của nó. Độ dời bằng không ở chỗ áp suất cao nhất và thấp nhất, và lớn nhất ở giữa. Một bước sóng $\lambda$ được đánh dấu. Các thay đổi được vẽ lớn hơn nhiều so với âm thanh thật.
:::

Không khí chuyển động dọc theo đường mà sóng truyền đi, nên âm thanh là một sóng dọc. Các thay đổi rất nhỏ. Trong một cuộc nói chuyện bình thường, áp suất dao động khoảng $\qty{0.02}{Pa}$ trên và dưới áp suất trong phòng. Đó là hai phần mười triệu của $\const{atm}$. Ở $\qty{1}{kHz}$ các lớp không khí dời đi chưa tới một phần trăm nghìn milimét. Tai vẫn nghe được. M2 bàn kĩ hơn về sóng âm trong một ống (@sec:stw-sound).

## Tốc độ của âm thanh

Hãy nhìn một quả pháo hoa nổ ở xa, và tiếng nổ tới sau tia chớp sáng. Ánh sáng vượt quãng đường gần như ngay lập tức, nên độ trễ là thời gian âm thanh cần để đi. Tốc độ của âm thanh trong không khí ở $\qty{20}{°C}$ vào khoảng $\qty{343}{m/s}$ [@cramer1993]. Nó đi một kilômét trong khoảng ba giây. Từ đó có quy tắc cho một cơn giông. Đếm số giây từ tia chớp tới tiếng sấm, rồi chia cho ba để được khoảng cách tính bằng kilômét.

Tốc độ phụ thuộc vào nhiệt độ của không khí. Không khí ấm hơn có các phân tử nhanh hơn, và chúng truyền một cú đẩy đi nhanh hơn. @fig:mus-sound-speed vẽ tốc độ lấy từ bộ dữ liệu `speed-of-sound-air` của M2, được tính từ công thức của Cramer cho không khí thật [@cramer1993]. Giữa $\qty{0}{°C}$ và $\qty{30}{°C}$, tốc độ trong không khí khô tăng từ $\qty{331.45}{m/s}$ lên $\qty{349.15}{m/s}$, thêm $\qty{0.59}{m/s}$ cho mỗi độ. Không khí ẩm nhanh hơn một chút, tới $\qty{2.3}{m/s}$ ở $\qty{30}{°C}$.

::: figure fig:mus-sound-speed {fig=b1-09-sound-speed width=0.85}
Tốc độ của âm thanh trong không khí theo nhiệt độ, từ bộ dữ liệu `speed-of-sound-air`. Các chấm là không khí khô, và các vòng tròn rỗng là không khí có độ ẩm tương đối 100 phần trăm. Đường thẳng là mô hình của @eq:mus-sound-speed, được khớp ở $\qty{0}{°C}$ và đi qua các điểm khô.
:::

Một mô hình đơn giản bám theo các điểm khô. Với một khí lí tưởng, tốc độ của âm thanh tăng theo căn bậc hai của nhiệt độ tuyệt đối $T$:
$$ v = \qty{331.45}{m/s}\,\sqrt{\frac{T}{\qty{273.15}{K}}} . $$ {#eq:mus-sound-speed}
Mô hình đúng cho không khí khô gần áp suất ở mực nước biển, và nó bỏ qua các thay đổi nhỏ của chất khí theo nhiệt độ. Ở $\qty{30}{°C}$ nó cho $\qty{349.18}{m/s}$, khác dữ liệu $\qty{0.03}{m/s}$.

::: example ex:mus-wavelength (Bước sóng của nốt A4)
Nốt A4, nốt mà cả dàn nhạc lên dây theo, có tần số $\qty{440}{Hz}$. Hãy tìm bước sóng của nó trong không khí khô ở $\qty{20}{°C}$, và vào một ngày nóng ở $\qty{35}{°C}$.

*Ước lượng.* Một sóng có tốc độ $v$ và tần số $f$ đi được một bước sóng trong mỗi chu kì $1/f$, nên $\lambda = v/f$. Con số đó vào khoảng $340/440$, nhỏ hơn một mét một chút.

*Lời giải.* Dữ liệu cho $\qty{343.36}{m/s}$ ở $\qty{20}{°C}$, nên
$$ \lambda = \frac{v}{f} = \frac{\qty{343.36}{m/s}}{\qty{440}{Hz}} = \qty{0.780}{m} . $$
Dữ liệu dừng ở $\qty{30}{°C}$, nên với $\qty{35}{°C}$ ta dùng mô hình. @eq:mus-sound-speed cho $v = \qty{331.45}{m/s} \times \sqrt{308{,}15/273{,}15} = \qty{352.0}{m/s}$, và
$$ \lambda = \frac{\qty{352.0}{m/s}}{\qty{440}{Hz}} = \qty{0.800}{m} . $$

*Kiểm tra.* Sóng dài hơn 2,5 phần trăm vào ngày nóng. Đó là một nửa của mức tăng 5 phần trăm của nhiệt độ tuyệt đối, đúng như căn bậc hai cho biết. Tần số vẫn là $\qty{440}{Hz}$, vì nguồn âm quyết định nó.
:::

Nguồn âm quyết định tần số, còn không khí quyết định tốc độ. Vì thế một căn phòng nóng làm lệch cao độ của một cây sáo, như @sec:mus-pipes cho thấy, nhưng không làm lệch cao độ của một cây guitar.

## Tần số và cao độ

Một âm lặp lại có chu kì $T_\mathrm{p}$, thời gian của một chu trình. Tần số $f = 1/T_\mathrm{p}$ của nó là số chu trình trong mỗi giây, tính bằng héc. Dọc theo không khí, một chu trình chiếm một bước sóng $\lambda$, và
$$ v = f\lambda . $$ {#eq:mus-wave-speed}
Tai nghe tần số là [cao độ]{.idx} của âm. Tần số cao hơn là nốt cao hơn. Cao độ là cách ta cảm nhận một tần số, nên nó không đổi khi âm to lên hay khi âm đi qua một căn phòng ấm hơn.

Một tai trẻ nghe được từ khoảng $\qty{20}{Hz}$ tới khoảng $\qty{20}{kHz}$. Đầu trên của vùng nghe giảm theo tuổi, và nhiều người lớn nghe được rất ít trên $\qty{15}{kHz}$. Ở $\qty{20}{°C}$ âm thấp nhất mà ta nghe có bước sóng $\qty{17}{m}$, dài hơn một chiếc xe buýt. Âm cao nhất có bước sóng $\qty{1.7}{cm}$, bằng bề ngang một đầu ngón tay. @fig:mus-ranges đặt các nốt của vài nhạc cụ vào vùng này.

::: figure fig:mus-ranges {fig=b1-09-ranges width=1}
Vùng nghe được và các vùng tần số cơ bản của vài nhạc cụ, trên một trục tần số lôgarit từ $\qty{10}{Hz}$ tới $\qty{20}{kHz}$. Các thanh cho thấy tần số cơ bản của mỗi nốt. Một cây đàn piano đi từ $\qty{27.5}{Hz}$ tới $\qty{4186}{Hz}$. Một cây guitar bắt đầu ở $\qty{82.4}{Hz}$, một cây violin ở $\qty{196}{Hz}$ và một cây sáo ở $\qty{262}{Hz}$, và một thanh cho thấy giọng hát. Các hoạ âm cao hơn của mỗi nốt vươn lên xa hơn.
:::

Trục của @fig:mus-ranges là trục lôgarit, và điều đó khớp với tai. Hai nốt cách nhau một quãng tám khác nhau một thừa số 2 về tần số, dù chúng nằm ở đâu. Vậy $\qty{110}{Hz}$ và $\qty{220}{Hz}$ nghe cách xa nhau đúng bằng $\qty{1760}{Hz}$ và $\qty{3520}{Hz}$. Vùng nghe được trải khoảng mười quãng tám. Ở phần sau của chương này, thang âm nhạc được dựng trên thừa số này.

## Độ to

Một nốt to và một nốt nhỏ có thể có cùng cao độ. Cái thay đổi là độ lớn của dao động áp suất, tức biên độ của nó. Tai xử lí được một khoảng rất rộng. Âm nhỏ nhất mà một tai trẻ nghe được ở $\qty{1}{kHz}$ có biên độ áp suất khoảng $\qty{20}{µPa}$. Một âm làm đau tai có khoảng $\qty{20}{Pa}$, lớn hơn một triệu lần.

Vì thế độ to được cho trên một thang lôgarit, bằng đêxiben. Mức cường độ âm của một âm có biên độ áp suất $p$ là
$$ L_p = 20\log_{10}\frac{p}{p_0}\ \mathrm{dB}, \qquad p_0 = \qty{20}{µPa} . $$ {#eq:mus-decibel}
Ở đây $p$ và $p_0$ đều là biên độ. Máy đo âm lấy giá trị căn quân phương của áp suất thay cho biên độ, nên với một âm đơn nó chỉ thấp hơn 3 dB. Âm nhỏ nhất là 0 dB, một cuộc nói chuyện ở $\qty{0.02}{Pa}$ là 60 dB, và âm làm đau tai là 120 dB. Một âm có biên độ áp suất gấp đôi thì to hơn 6 dB. Đêxiben và cách tai đánh giá mỗi tần số thuộc về âm học, và M6 bàn về chúng đầy đủ. Trong chương này, độ to và cao độ là hai chuyện riêng: một là biên độ, cái kia là tần số.

::: check chk:mus-sound
1. Bạn thấy tia chớp và nghe tiếng sấm $\qty{6.0}{s}$ sau đó, trong không khí ở $\qty{20}{°C}$. Tia chớp ở cách bao xa?
2. Hãy tìm bước sóng của nốt thấp nhất của guitar, $\qty{82.4}{Hz}$, trong không khí ở $\qty{0}{°C}$.
3. Một con phố ở mức 80 dB và một căn phòng yên tĩnh ở mức 40 dB. Biên độ áp suất của chúng khác nhau bao nhiêu lần?
:::
