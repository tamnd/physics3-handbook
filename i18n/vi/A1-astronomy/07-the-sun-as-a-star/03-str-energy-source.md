---
title: Điều gì có thể nuôi Mặt Trời?
source: content/A1-astronomy/07-the-sun-as-a-star/03-str-energy-source.md
source_hash: "62615942"
translator: agent:m1ch08
reviewed_by: ""
---

Mặt Trời phát ra $\qty{3.83e26}{W}$, và nó đã làm như vậy trong một thời gian dài. Bao lâu, và cái gì nuôi nó? Vào thế kỉ mười chín, câu hỏi này đặt các nhà vật lí đối đầu với các nhà địa chất và các nhà sinh học. Vật lí khi đó biết hai nguồn nhiệt, hóa học và hấp dẫn, và không nguồn nào giữ được Mặt Trời sáng lâu bằng khoảng thời gian mà đá và hóa thạch dường như cần. Mục này xác định tuổi của Trái Đất, thử hai nguồn cũ, và theo lối thoát đã mở ra vào năm 1920.

## Trái Đất bao nhiêu tuổi?

Một số nguyên tử là những chiếc đồng hồ. Một hạt nhân urani-238 phân rã, qua một chuỗi các bước ngắn ngủi, thành chì-206, và một nửa của bất kì lượng nào của nó mất đi sau $\qty{4.468e9}{yr}$, tức chu kì bán rã của nó. Urani-235 phân rã thành chì-207 với chu kì bán rã $\qty{7.04e8}{yr}$. Một loại chì thứ ba, chì-204, không do phân rã nào tạo ra, nên lượng của nó trong một khối đá giữ nguyên. Khi đó tỉ số của các đồng vị chì so với chì-204 tăng theo thời gian, với tốc độ do lượng urani trong khối đá quyết định.

::: derivation der:str-isochron (Đường đẳng thời chì)
Một vật thể hình thành cách đây một thời gian $t$, với chì có các tỉ số $x_0 = {}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ và $y_0 = {}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$, và từ đó đến nay nó không mất và không nhận thêm urani hay chì. Một hạt nhân phân rã với xác suất không đổi $\lambda$ trong một đơn vị thời gian, nên một số $N$ hạt nhân hôm nay lúc đầu là $N e^{\lambda t}$, và $N(e^{\lambda t} - 1)$ trong số đó đã phân rã. Gọi $\mu$ là tỉ số của urani-238 so với chì-204 trong vật thể hôm nay, và $k$ là tỉ số của urani-238 so với urani-235, như nhau trong mọi vật thể của Hệ Mặt Trời. Với $\lambda_8$ và $\lambda_5$ cho hai loại urani, các tỉ số hôm nay là
$$ x = x_0 + \mu \left( e^{\lambda_8 t} - 1 \right) , \qquad y = y_0 + \frac{\mu}{k} \left( e^{\lambda_5 t} - 1 \right) . $$
Khử $\mu$, đại lượng khác nhau giữa các vật thể:
$$ \frac{y - y_0}{x - x_0} = \frac{e^{\lambda_5 t} - 1}{k \left( e^{\lambda_8 t} - 1 \right)} . $$ {#eq:str-isochron}
Vế phải chỉ phụ thuộc vào $t$. Vậy các vật thể hình thành cùng một lúc từ cùng một loại chì nằm trên một đường thẳng đi qua $(x_0, y_0)$, dù lượng urani của chúng là bao nhiêu, và hệ số góc của đường thẳng cho tuổi của chúng.
:::

Năm 1956, Clair Patterson đo chì trong ba thiên thạch đá và hai thiên thạch sắt [@patterson1956]. Thiên thạch sắt hầu như không chứa urani, nên chì của chúng gần với chì lúc ban đầu. Năm điểm nằm trên một đường thẳng, @fig:str-isochron. Hệ số góc của nó là 0,603. Với các chu kì bán rã ngày nay và $k = 137.88$, @eq:str-isochron cho $t = \qty{4.51e9}{yr}$. Patterson, với các chu kì bán rã thời đó, đưa ra $\qty{4.55e9}{yr} \pm \qty{0.07e9}{yr}$. Ông cũng chỉ ra rằng chì từ đáy đại dương, một hỗn hợp chì của cả Trái Đất, nằm trên cùng đường thẳng đó. Trái Đất và các thiên thạch đã hình thành cùng nhau.

::: figure fig:str-isochron {fig=a1-07-isochron width=0.8}
Đường đẳng thời chì của Patterson [@patterson1956]. Tỉ số chì-207 trên chì-204 theo tỉ số chì-206 trên chì-204, trong ba thiên thạch đá (Nuevo Laredo, Forest City và Modoc) và hai thiên thạch sắt (Henbury và Canyon Diablo). Đường liền là đường khớp với năm điểm, có hệ số góc 0,603. Các đường nét đứt cho thấy hệ số góc theo @eq:str-isochron ứng với các tuổi 3,0 và 6,0 tỉ năm, đi qua chì của các thiên thạch sắt.
:::

Từ đó đến nay các tuổi đã trở nên chính xác hơn nhiều. Những hạt rắn cổ nhất của Hệ Mặt Trời, các bao thể màu trắng trong một số thiên thạch, đã hình thành cách đây $\qty{4567.30e6}{yr} \pm \qty{0.16e6}{yr}$ [@connelly2012]. Trái Đất khoảng $\qty{4.54e9}{yr}$ tuổi, chính xác đến khoảng 1 phần trăm [@dalrymple2001]. Các hạt khoáng vật zircon từ Tây Úc, $\qty{4.4e9}{yr}$ tuổi, mang dấu vết của nước lỏng [@wilde2001]. Mặt Trời hình thành cùng với Hệ Mặt Trời, và trong phần lớn thời gian đó nó đã giữ cho Trái Đất đủ ấm để có nước lỏng.

Để sáng với công suất hiện nay trong $t = \qty{4.57e9}{yr}$, Mặt Trời phải tỏa ra
$$ \frac{L_\odot t}{M_\odot} = \frac{\qty{3.828e26}{W} \times \qty{1.44e17}{s}}{\qty{1.988e30}{kg}} = \qty{2.8e13}{J/kg} $$
cho mỗi kilôgam khối lượng của nó. Các mô hình Mặt Trời cho biết nó mờ hơn khoảng 30 phần trăm khi còn trẻ [@gough1981], điều này làm nhu cầu giảm đi một chút nhưng không làm thay đổi cỡ lớn của nó. Con số này là phép thử cho mọi nguồn năng lượng.

## Một Mặt Trời hóa học

Một ngọn lửa biến năng lượng hóa học thành nhiệt. Than đá cho khoảng $\qty{3e7}{J/kg}$ khi cháy, chỉ tính khối lượng của than. Trong đời sống hằng ngày đó là một lượng lớn, và ví dụ tiếp theo cho thấy nó còn thiếu xa đến đâu.

::: example ex:str-coal (Một Mặt Trời bằng than)
Giả sử Mặt Trời được làm bằng than cháy với tốc độ cần để phát ra $L_\odot = \qty{3.828e26}{W}$, và than cho $\qty{3e7}{J/kg}$. Bỏ qua ôxi. Nó có thể sáng trong bao lâu?

Toàn bộ năng lượng là $E = M_\odot \times \qty{3e7}{J/kg} = \qty{1.988e30}{kg} \times \qty{3e7}{J/kg} = \qty{6.0e37}{J}$. Với tốc độ $L_\odot$, nó kéo dài
$$ t = \frac{E}{L_\odot} = \frac{\qty{6.0e37}{J}}{\qty{3.828e26}{W}} = \qty{1.6e11}{s} , $$
tức $\qty{4.9e3}{yr}$, vì một năm là $\qty{3.156e7}{s}$. Lượng ôxi để đốt than sẽ thêm vào 2,7 lần khối lượng của than mà không thêm năng lượng, nên một Mặt Trời thật bằng than và ôxi sẽ kéo dài ít hơn, khoảng 1300 năm.
:::

Một Mặt Trời bằng than được thắp lên khi các kim tự tháp Ai Cập được xây, khoảng 4500 năm trước, thì đến nay gần như đã cháy hết. Những nhiên liệu hóa học tốt nhất cho nhiều nhất chỉ gấp vài lần than trên mỗi kilôgam. Lí do nằm ở độ lớn của năng lượng hóa học: một phản ứng dời electron giữa các nguyên tử và cho vài electronvôn cho mỗi nguyên tử. Nhu cầu $\qty{2.8e13}{J/kg}$, tính cho mỗi nucleon, là $\qty{2.8e13}{J/kg} \times \const{m_p} = \qty{4.6e-14}{J}$, tức $\qty{0.29}{MeV}$, gấp khoảng một trăm nghìn lần những gì hóa học cho.

## Một Mặt Trời co lại

Hấp dẫn là nguồn còn lại. Một hòn đá rơi thì nhận thêm động năng, và khi nó chạm đất, năng lượng đó trở thành nhiệt. Một quả cầu khí co lại giống như nhiều hòn đá cùng rơi: mỗi lớp dịch một chút về phía tâm, và khí bị nung nóng. Ngày 7 tháng 2 năm 1854, trong một bài giảng ở Königsberg, Hermann von Helmholtz đề xuất rằng Mặt Trời co lại và nhờ đó biến năng lượng hấp dẫn thành nhiệt [@kragh2016]. Ông tính được rằng nếu đường kính Mặt Trời co lại một phần mười nghìn, nhiệt sinh ra sẽ bù được phần mất mát của nó trong khoảng 2100 năm.

::: derivation der:str-contraction (Năng lượng của một quả cầu co lại)
Xét một quả cầu khối lượng $M$, bán kính $R$, có cùng khối lượng riêng $\rho$ ở mọi nơi. Dựng nó từ ngoài vào, từng lớp một. Khi nó đã lớn đến bán kính $r$, nó chứa $m(r) = \frac{4}{3}\pi r^3 \rho$. Mang lớp vỏ tiếp theo, có khối lượng $\mathrm{d}m = 4\pi r^2 \rho\, \mathrm{d}r$, từ rất xa đến bề mặt của nó. Theo @eq:gravitational-potential-energy, thế năng thay đổi một lượng $-G m(r)\, \mathrm{d}m / r$. Cộng tất cả các lớp vỏ:
$$ U = -\int_0^R \frac{G}{r} \cdot \frac{4}{3}\pi r^3 \rho \cdot 4\pi r^2 \rho \, \mathrm{d}r = -\frac{16\pi^2}{15} G \rho^2 R^5 = -\frac{3}{5} \frac{G M^2}{R} , $$
với $\rho = 3M/(4\pi R^3)$ ở bước cuối. Nếu bán kính co lại một lượng $\mathrm{d}R$, năng lượng giảm $\frac{3}{5}GM^2\,\mathrm{d}R/R^2$. Không phải tất cả có thể thoát ra dưới dạng ánh sáng. Một quả cầu khí tự đỡ được chính trọng lượng của nó thì phải nóng lên bên trong khi co lại: A2 chỉ ra rằng một nửa năng lượng giải phóng làm nóng khí, và một nửa có thể bức xạ đi. Vậy một quả cầu có độ trưng $L$ co lại đều đặn cần
$$ L = \frac{3}{10} \frac{G M^2}{R^2} \left| \frac{\mathrm{d}R}{\mathrm{d}t} \right| . $$ {#eq:str-shrink-rate}
:::

Với Mặt Trời, @eq:str-shrink-rate cho $|\mathrm{d}R/\mathrm{d}t| = 10 L_\odot R_\odot^2/(3GM_\odot^2) = \qty{2.3e-6}{m/s}$, tức $\qty{74}{m}$ mỗi năm. Trong một nghìn năm, bán kính sẽ co lại $\qty{74}{km}$, và bán kính góc giảm $\qty{0.1}{″}$. Không phép đo nào của thế kỉ mười chín có thể thấy được điều đó. Không thể bác bỏ sự co lại bằng cách nhìn Mặt Trời. Chỉ có thể kiểm tra nó qua tuổi của Mặt Trời.

Thang thời gian của sự co lại là năng lượng hấp dẫn chia cho công suất. Bỏ qua thừa số phụ thuộc vào bên trong ngôi sao, và định nghĩa **thời gian Kelvin-Helmholtz**
$$ t_\mathrm{KH} = \frac{G M^2}{R L} . $$ {#eq:str-kh}

::: example ex:str-kh (Thời gian Kelvin-Helmholtz của Mặt Trời)
Tìm $t_\mathrm{KH}$ của Mặt Trời. Sau đó tìm khoảng thời gian Mặt Trời có thể đã sáng với công suất hiện nay nếu nó co lại từ một đám mây loãng đến kích thước hiện tại với khối lượng riêng đồng đều.

Theo @eq:str-kh,
$$ t_\mathrm{KH} = \frac{\const{G} \times (\qty{1.988e30}{kg})^2}{\qty{6.957e8}{m} \times \qty{3.828e26}{W}} = \qty{9.90e14}{s} = \qty{3.14e7}{yr} . $$
Một quả cầu đồng chất có $|U| = \frac{3}{5}GM^2/R$, và một nửa trong số đó đã được bức xạ đi, nên Mặt Trời có thể đã sáng trong $\frac{3}{10} t_\mathrm{KH} = \qty{9.4e6}{yr}$.
:::

Mặt Trời thật đặc hơn nhiều ở tâm so với ở mép, nên khí của nó đã rơi xa hơn và $|U|$ lớn hơn so với một quả cầu đồng chất. Các mô hình Mặt Trời cho giá trị gấp hai đến ba lần, và thời gian tăng lên khoảng 20 đến 30 triệu năm. Helmholtz và Kelvin tìm được khoảng 20 triệu năm [@kragh2016]. Thừa số đứng trước $t_\mathrm{KH}$ thay đổi theo mô hình, và nó nằm trong khoảng từ 0,3 đến 1. Thời gian Kelvin-Helmholtz cho biết hấp dẫn có thể nuôi Mặt Trời trong vài chục triệu năm, chứ không phải hàng tỉ năm.

## Kelvin và các nhà địa chất

Năm 1862, William Thomson, về sau là Lord Kelvin, đi sâu vào sự co lại. Ông viết rằng có vẻ "nhìn chung rất có thể là Mặt Trời chưa chiếu sáng Trái Đất đến 100 000 000 năm, và gần như chắc chắn là chưa đến 500 000 000 năm" [@thomson1862sun]. Cùng năm đó, ông tìm ra tuổi của Trái Đất từ sự nguội đi của nó: nhiệt chảy ra qua đá của vỏ Trái Đất, và nhiệt độ tăng theo độ sâu trong các hầm mỏ, cho một tuổi từ 20 đến 400 triệu năm. Về sau ông thu hẹp nó còn 20 đến 40 triệu năm [@england2007].

Các nhà địa chất và các nhà sinh học cần nhiều hơn thế. Trong lần xuất bản đầu tiên của *Nguồn gốc các loài* năm 1859, Charles Darwin ước tính rằng sự bào mòn vùng Weald, một thung lũng ở miền nam nước Anh, đã mất khoảng 300 triệu năm [@darwin1859]. Tiến hóa bằng chọn lọc tự nhiên cần những khoảng thời gian dài, và vật lí của Kelvin dường như cấm điều đó. Các con số của Kelvin đến từ một nền vật lí trông có vẻ vững chắc, và phần lớn các nhà vật lí đứng về phía ông.

Hai chỗ sai đã được tìm ra. Năm 1895, kĩ sư John Perry chỉ ra rằng nếu bên trong Trái Đất dẫn nhiệt tốt hơn lớp vỏ của nó, chẳng hạn nhờ dòng chảy chậm, thì sự nguội đi kéo dài lâu hơn nhiều, đến hàng tỉ năm [@england2007]. Năm 1896, Henri Becquerel phát hiện ra hiện tượng phóng xạ, và năm 1903, Pierre Curie và Albert Laborde phát hiện rằng rađi tỏa nhiệt không ngừng [@kragh2016]. Đá phóng xạ làm nóng Trái Đất từ bên trong, và chúng cũng cho biết tuổi của nó. Năm 1913, Arthur Holmes đưa ra tuổi 1,6 tỉ năm từ sự phân rã của urani [@dalrymple2001]. Các tuổi cứ tăng dần cho đến tuổi của Patterson, @fig:str-age-history.

::: figure fig:str-age-history {fig=a1-07-age-history width=1}
Các ước tính tuổi của Trái Đất và thời gian Mặt Trời đã sáng, theo năm đưa ra ước tính, trên thang lôgarit của thời gian. Thời gian của Darwin cho vùng Weald (1859) [@darwin1859]; các tuổi của Kelvin cho Mặt Trời và cho Trái Đất nguội dần (1862) và khoảng giá trị về sau của ông (1897) [@thomson1862sun; @england2007]; Holmes (1913) [@dalrymple2001]; Patterson (1956) [@patterson1956]; những hạt cổ nhất của Hệ Mặt Trời (2012) [@connelly2012]. Các thanh cho thấy khoảng giá trị mà các tác giả đưa ra.
:::

Phóng xạ cứu được tuổi của Trái Đất, nhưng không cứu được Mặt Trời. Năm 1905, Rutherford đề xuất rằng vài phần triệu rađi trong Mặt Trời sẽ giữ cho nó sáng [@kragh2016]. Rađi phân rã với chu kì bán rã 1600 năm, và phổ của Mặt Trời không cho thấy dấu hiệu nào của nó. Mặt Trời cần một nguồn giàu năng lượng gấp một triệu lần than trên mỗi kilôgam, và là nguồn được làm từ những nguyên tố phổ biến của các ngôi sao.

## Eddington và khối lượng của nguyên tử

Năm 1920, Francis Aston cân các nguyên tử bằng khối phổ kế mới của ông. Ông thấy nguyên tử heli có khối lượng 4, theo đơn vị mà ôxi có khối lượng 16, trong khi hiđrô có 1,008 [@aston1920]. Bốn nguyên tử hiđrô có khối lượng 4,032, và một nguyên tử heli có 4,000. Nếu bốn nguyên tử hiđrô có thể kết hợp thành một nguyên tử heli, khối lượng $4.032 - 4.000 = 0.032$, tức 0,8 phần trăm khối lượng, sẽ biến mất. Theo $E = mc^2$ (@eq:fst-rest-energy), nó sẽ thoát ra dưới dạng năng lượng.

Tháng 8 năm 1920, Arthur Eddington đưa ý tưởng này vào bài diễn văn của ông trước Hiệp hội Anh (British Association) ở Cardiff [@eddington1920]. Ông nói rằng nếu các ngôi sao được tạo thành một phần từ hiđrô đang chậm chạp biến thành heli, thì "nếu 5 phần trăm khối lượng của một ngôi sao lúc đầu là các nguyên tử hiđrô, đang dần dần kết hợp lại để tạo thành các nguyên tố phức tạp hơn, thì tổng nhiệt lượng giải phóng ra sẽ thừa đủ cho nhu cầu của chúng ta, và ta không cần tìm đâu xa hơn nữa cho nguồn năng lượng của một ngôi sao." Các khối lượng ngày nay cho 0,71 phần trăm, chứ không phải 0,8. Với mỗi kilôgam hiđrô biến thành heli, năng lượng là $0.0071\, c^2 = \qty{6.4e14}{J/kg}$, gấp 21 triệu lần của than. Để cho $\qty{2.8e13}{J/kg}$ của cả Mặt Trời, $2.8 \times 10^{13} / 6.4 \times 10^{14} = 4.4$ phần trăm khối lượng của nó phải đã biến thành heli cho đến nay, gần với con số 5 phần trăm của Eddington.

@fig:str-timescales đặt ba nguồn cạnh nhau, mỗi nguồn được biểu diễn bằng thời gian nó có thể nuôi Mặt Trời với công suất hiện nay.

::: figure fig:str-timescales {fig=a1-07-timescales width=1}
Mỗi nguồn có thể giữ cho Mặt Trời sáng với công suất hiện nay trong bao lâu, trên thang lôgarit của thời gian tính bằng năm. Một Mặt Trời bằng than kéo dài vài nghìn năm (@ex:str-coal), và Mặt Trời co lại kéo dài hàng chục triệu năm (@ex:str-kh). Phản ứng nhiệt hạch hiđrô thành heli trong một phần mười khối lượng của nó kéo dài khoảng 10 tỉ năm. Tuổi của Trái Đất và của những hạt cổ nhất của Hệ Mặt Trời, 4,5 đến 4,6 tỉ năm, được đánh dấu để so sánh [@connelly2012].
:::

Eddington biết năng lượng có thể đến từ đâu, nhưng không biết bằng cách nào. Hai proton đẩy nhau, và ở nhiệt độ của lõi, chúng dường như chuyển động quá chậm để chạm được vào nhau. Vật lí lượng tử, và Hans Bethe vào năm 1939, đã đưa ra câu trả lời [@bethe1939]. Mục tiếp theo đi theo các phản ứng đó.

::: check chk:str-energy-source
1. Trong @eq:str-isochron, hệ số góc của đường thẳng bằng bao nhiêu đối với một vật thể mới hình thành cách đây ít lâu, với $t$ gần bằng không?
2. Vì sao chì của các thiên thạch sắt đánh dấu điểm đầu của đường thẳng?
3. Than cho $\qty{3e7}{J/kg}$. Như thế là bao nhiêu năng lượng cho mỗi nguyên tử cacbon, tính bằng jun và bằng electronvôn? Lấy khối lượng của một nguyên tử cacbon là $12\,m_\mathrm{u}$.
4. Thời gian Kelvin-Helmholtz thay đổi bao nhiêu nếu một ngôi sao có cùng khối lượng và bán kính nhưng sáng gấp mười lần?
5. Vì sao sự co lại của Mặt Trời $\qty{74}{m}$ mỗi năm không thể thấy được vào thế kỉ mười chín?
6. Mỗi giây Mặt Trời biến bao nhiêu khối lượng thành năng lượng?
:::
