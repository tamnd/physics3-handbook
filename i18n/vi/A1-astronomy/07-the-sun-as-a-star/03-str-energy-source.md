---
title: Điều gì có thể nuôi Mặt Trời?
source: content/A1-astronomy/07-the-sun-as-a-star/03-str-energy-source.md
source_hash: 9df5385b
translator: agent:m1ch08
reviewed_by: ""
---

Mặt Trời phát ra $\qty{3.83e26}{W}$, và đã phát như thế từ rất lâu. Lâu đến đâu, và cái gì nuôi nó? Vào thế kỉ mười chín, câu hỏi này đẩy các nhà vật lí vào thế đối đầu với các nhà địa chất và sinh học. Vật lí khi ấy chỉ biết hai nguồn nhiệt là hóa học và hấp dẫn. Nhưng không nguồn nào giữ cho Mặt Trời sáng được lâu như đá và hóa thạch dường như đòi hỏi. Để giải quyết, trước hết ta xác định tuổi Trái Đất, rồi thử hai nguồn cũ, sau đó đi theo lối ra đã mở vào năm 1920.

## Trái Đất bao nhiêu tuổi?

Có những nguyên tử là đồng hồ. Hạt nhân urani-238 phân rã qua một chuỗi bước ngắn ngủi rồi thành chì-206. Sau $\qty{4.468e9}{yr}$, tức chu kì bán rã của nó, một lượng urani-238 bất kì chỉ còn một nửa. Urani-235 phân rã thành chì-207 với chu kì bán rã $\qty{7.04e8}{yr}$. Loại chì thứ ba, chì-204, không sinh ra từ phân rã nào, nên lượng chì-204 trong đá giữ nguyên. Vì thế tỉ số giữa các đồng vị chì và chì-204 tăng dần theo thời gian, với tốc độ do lượng urani trong đá quyết định.

::: derivation der:str-isochron (Đường đẳng thời chì)
Một vật thể hình thành cách đây thời gian $t$, với chì có các tỉ số $x_0 = {}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ và $y_0 = {}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$, và từ đó đến nay không mất đi hay nhận thêm chút urani hay chì nào. Mỗi hạt nhân phân rã với xác suất không đổi $\lambda$ trong một đơn vị thời gian, nên $N$ hạt nhân hôm nay lúc đầu là $N e^{\lambda t}$, và đã có $N(e^{\lambda t} - 1)$ hạt nhân phân rã. Gọi $\mu$ là tỉ số urani-238 trên chì-204 trong vật thể hôm nay. Gọi $k$ là tỉ số urani-238 trên urani-235, như nhau ở mọi vật thể trong Hệ Mặt Trời. Với $\lambda_8$ và $\lambda_5$ là hằng số phóng xạ của hai loại urani, các tỉ số hôm nay là
$$ x = x_0 + \mu \left( e^{\lambda_8 t} - 1 \right) , \qquad y = y_0 + \frac{\mu}{k} \left( e^{\lambda_5 t} - 1 \right) . $$
Khử $\mu$, vốn khác nhau giữa các vật thể:
$$ \frac{y - y_0}{x - x_0} = \frac{e^{\lambda_5 t} - 1}{k \left( e^{\lambda_8 t} - 1 \right)} . $$ {#eq:str-isochron}
Vế phải chỉ phụ thuộc vào $t$. Vậy những vật thể hình thành cùng lúc từ cùng một loại chì sẽ nằm trên một đường thẳng qua $(x_0, y_0)$, dù chúng chứa bao nhiêu urani. Hệ số góc của đường thẳng cho biết tuổi của chúng.
:::

Năm 1956, Clair Patterson đo chì trong ba thiên thạch đá và hai thiên thạch sắt [@patterson1956]. Thiên thạch sắt hầu như không có urani, nên chì trong đó gần với chì lúc ban đầu. Năm điểm nằm trên cùng một đường thẳng, @fig:str-isochron, có hệ số góc 0,603. Với các chu kì bán rã ngày nay và $k = 137.88$, @eq:str-isochron cho $t = \qty{4.51e9}{yr}$. Dùng các chu kì bán rã thời đó, Patterson đưa ra $\qty{4.55e9}{yr} \pm \qty{0.07e9}{yr}$. Ông còn chỉ ra rằng chì ở đáy đại dương, vốn là hỗn hợp chì của cả Trái Đất, cũng nằm trên đường thẳng ấy. Vậy Trái Đất và các thiên thạch đã hình thành cùng nhau.

::: figure fig:str-isochron {fig=a1-07-isochron width=0.8}
Đường đẳng thời chì của Patterson [@patterson1956]. Tỉ số chì-207 trên chì-204 theo tỉ số chì-206 trên chì-204, trong ba thiên thạch đá (Nuevo Laredo, Forest City và Modoc) và hai thiên thạch sắt (Henbury và Canyon Diablo). Đường liền là đường khớp với năm điểm, hệ số góc 0,603. Các đường nét đứt đi qua chì của thiên thạch sắt, với hệ số góc theo @eq:str-isochron ứng với tuổi 3,0 và 6,0 tỉ năm.
:::

Từ đó đến nay, các phép xác định tuổi đã chính xác hơn nhiều. Những hạt rắn cổ nhất của Hệ Mặt Trời là các bao thể màu trắng trong một số thiên thạch, hình thành cách đây $\qty{4567.30e6}{yr} \pm \qty{0.16e6}{yr}$ [@connelly2012]. Trái Đất khoảng $\qty{4.54e9}{yr}$ tuổi, sai số chừng 1 phần trăm [@dalrymple2001]. Những hạt khoáng zircon ở Tây Úc, $\qty{4.4e9}{yr}$ tuổi, mang dấu vết của nước lỏng [@wilde2001]. Mặt Trời hình thành cùng Hệ Mặt Trời, và trong phần lớn quãng thời gian ấy nó đã giữ Trái Đất đủ ấm để có nước lỏng.

Việc đó cần nhiều năng lượng. Để sáng với công suất hiện nay trong $t = \qty{4.57e9}{yr}$, mỗi kilôgam Mặt Trời phải tỏa ra
$$ \frac{L_\odot t}{M_\odot} = \frac{\qty{3.828e26}{W} \times \qty{1.44e17}{s}}{\qty{1.988e30}{kg}} = \qty{2.8e13}{J/kg} $$
Theo các mô hình, Mặt Trời lúc trẻ mờ hơn khoảng 30 phần trăm [@gough1981]. Điều này làm nhu cầu giảm đi chút ít nhưng không đổi cỡ lớn của nó. Mọi nguồn năng lượng đều phải vượt qua phép thử bằng con số này.

## Mặt Trời hóa học

Phỏng đoán đầu tiên là lửa, vốn biến năng lượng hóa học thành nhiệt. Than đá khi cháy cho khoảng $\qty{3e7}{J/kg}$, chỉ tính khối lượng than. Trong đời thường đó là lượng lớn, nhưng ví dụ dưới đây cho thấy nó còn thiếu xa đến mức nào.

::: example ex:str-coal (Mặt Trời bằng than)
Giả sử Mặt Trời làm bằng than, cháy với tốc độ đủ để phát ra $L_\odot = \qty{3.828e26}{W}$, và than cho $\qty{3e7}{J/kg}$. Bỏ qua ôxi. Tìm thời gian Mặt Trời có thể sáng.

Toàn bộ năng lượng là $E = M_\odot \times \qty{3e7}{J/kg} = \qty{1.988e30}{kg} \times \qty{3e7}{J/kg} = \qty{6.0e37}{J}$. Với tốc độ $L_\odot$, năng lượng này kéo dài
$$ t = \frac{E}{L_\odot} = \frac{\qty{6.0e37}{J}}{\qty{3.828e26}{W}} = \qty{1.6e11}{s} , $$
tức $\qty{4.9e3}{yr}$, vì một năm là $\qty{3.156e7}{s}$. Lượng ôxi để đốt chỗ than ấy nặng gấp 2,7 lần than mà không thêm chút năng lượng nào. Vì vậy Mặt Trời thật bằng than và ôxi còn cháy ngắn hơn, chỉ khoảng 1300 năm.
:::

Nếu Mặt Trời bằng than được châm lửa từ khi người Ai Cập xây kim tự tháp, khoảng 4500 năm trước, thì đến nay nó đã gần cháy hết. Nhiên liệu tốt hơn cũng không cứu được, vì nhiên liệu hóa học tốt nhất cũng chỉ cho gấp vài lần than trên mỗi kilôgam. Tại sao hóa học lại yếu như vậy? Phản ứng hóa học chỉ dời electron giữa các nguyên tử và cho vài electronvôn trên mỗi nguyên tử. Nhưng mỗi nguyên tử cacbon chứa 12 nucleon, nên tính cho mỗi nucleon, than chỉ cho $\qty{3e7}{J/kg} \times \const{m_p} = \qty{5.0e-20}{J}$, tức $\qty{0.31}{eV}$. Còn nhu cầu $\qty{2.8e13}{J/kg}$, tính cho mỗi nucleon, là $\qty{2.8e13}{J/kg} \times \const{m_p} = \qty{4.6e-14}{J}$, tức $\qty{0.29}{MeV}$, gấp khoảng một triệu lần mức hóa học cho được.

## Mặt Trời co lại

Nguồn nhiệt còn lại mà thế kỉ mười chín biết là hấp dẫn. Hòn đá rơi thì có thêm động năng, và khi chạm đất, động năng ấy thành nhiệt. Quả cầu khí co lại cũng giống như rất nhiều hòn đá cùng rơi: mỗi lớp dịch vào gần tâm một chút, và khí nóng lên. Ngày 7 tháng 2 năm 1854, trong một bài giảng ở Königsberg, Hermann von Helmholtz đề xuất rằng Mặt Trời co lại và nhờ đó biến năng lượng hấp dẫn thành nhiệt [@kragh2016]. Ông tính rằng chỉ cần đường kính Mặt Trời co đi một phần mười nghìn là nhiệt sinh ra đủ bù phần mất mát trong khoảng 2100 năm.

::: derivation der:str-contraction (Năng lượng của quả cầu co lại)
Xét quả cầu khối lượng $M$, bán kính $R$, khối lượng riêng $\rho$ như nhau ở mọi chỗ. Ta dựng nó từng lớp một, bằng vật chất mang từ ngoài vào. Khi quả cầu đã lớn đến bán kính $r$, nó chứa $m(r) = \frac{4}{3}\pi r^3 \rho$. Mang lớp vỏ tiếp theo, khối lượng $\mathrm{d}m = 4\pi r^2 \rho\, \mathrm{d}r$, từ rất xa đến bề mặt. Theo @eq:gravitational-potential-energy, thế năng thay đổi một lượng $-G m(r)\, \mathrm{d}m / r$. Cộng tất cả các lớp vỏ:
$$ U = -\int_0^R \frac{G}{r} \cdot \frac{4}{3}\pi r^3 \rho \cdot 4\pi r^2 \rho \, \mathrm{d}r = -\frac{16\pi^2}{15} G \rho^2 R^5 = -\frac{3}{5} \frac{G M^2}{R} , $$
trong đó bước cuối dùng $\rho = 3M/(4\pi R^3)$. Khi bán kính co đi $\mathrm{d}R$, năng lượng giảm $\frac{3}{5}GM^2\,\mathrm{d}R/R^2$. Nhưng không phải tất cả đều thoát ra thành ánh sáng. Quả cầu khí tự đỡ được trọng lượng của mình thì khi co lại, bên trong phải nóng lên. A2 chỉ ra rằng một nửa năng lượng giải phóng làm nóng khí, nửa còn lại có thể bức xạ đi. Vậy quả cầu có độ trưng $L$, co lại đều đặn, cần
$$ L = \frac{3}{10} \frac{G M^2}{R^2} \left| \frac{\mathrm{d}R}{\mathrm{d}t} \right| . $$ {#eq:str-shrink-rate}
:::

Với Mặt Trời, @eq:str-shrink-rate cho $|\mathrm{d}R/\mathrm{d}t| = 10 L_\odot R_\odot^2/(3GM_\odot^2) = \qty{2.3e-6}{m/s}$, tức $\qty{74}{m}$ mỗi năm. Sau một nghìn năm, bán kính co đi $\qty{74}{km}$, còn bán kính góc giảm $\qty{0.1}{″}$. Không phép đo nào ở thế kỉ mười chín thấy được điều đó, nên nhìn Mặt Trời không thể bác bỏ sự co lại. Chỉ tuổi của Mặt Trời mới kiểm chứng được nó.

Sự co lại có thể kéo dài bao lâu? Thang thời gian của nó là năng lượng hấp dẫn chia cho công suất. Bỏ qua thừa số phụ thuộc vào cấu trúc bên trong ngôi sao, ta định nghĩa **thời gian Kelvin-Helmholtz**
$$ t_\mathrm{KH} = \frac{G M^2}{R L} . $$ {#eq:str-kh}

::: example ex:str-kh (Thời gian Kelvin-Helmholtz của Mặt Trời)
Tìm $t_\mathrm{KH}$ của Mặt Trời. Sau đó giả sử Mặt Trời co lại từ đám mây loãng đến kích thước hiện nay, với khối lượng riêng đồng đều. Tìm thời gian nó có thể đã sáng với công suất hiện nay.

Theo @eq:str-kh,
$$ t_\mathrm{KH} = \frac{\const{G} \times (\qty{1.988e30}{kg})^2}{\qty{6.957e8}{m} \times \qty{3.828e26}{W}} = \qty{9.90e14}{s} = \qty{3.14e7}{yr} . $$
Quả cầu đồng chất có $|U| = \frac{3}{5}GM^2/R$, và một nửa lượng này đã bức xạ đi, nên Mặt Trời có thể đã sáng trong $\frac{3}{10} t_\mathrm{KH} = \qty{9.4e6}{yr}$.
:::

Mặt Trời thật đặc ở tâm hơn ở mép nhiều, nên khí đã rơi xa hơn và $|U|$ lớn hơn so với quả cầu đồng chất. Các mô hình Mặt Trời cho giá trị gấp hai đến ba lần, và thời gian tăng lên khoảng 20 đến 30 triệu năm. Helmholtz và Kelvin tìm được khoảng 20 triệu năm [@kragh2016]. Thừa số đứng trước $t_\mathrm{KH}$ tùy mô hình, nhưng luôn nằm trong khoảng từ 0,3 đến 1. Như vậy thời gian Kelvin-Helmholtz cho biết hấp dẫn chỉ nuôi được Mặt Trời vài chục triệu năm, chứ không phải hàng tỉ năm.

## Kelvin và các nhà địa chất

Năm 1862, William Thomson, về sau là Lord Kelvin, đi sâu vào sự co lại. Ông viết rằng có vẻ "nhìn chung rất có thể Mặt Trời chưa chiếu sáng Trái Đất đến 100 000 000 năm, và gần như chắc chắn là chưa đến 500 000 000 năm" [@thomson1862sun]. Cùng năm đó, ông tìm tuổi Trái Đất từ sự nguội đi của nó. Nhiệt thoát ra qua lớp vỏ, cùng với việc nhiệt độ tăng theo độ sâu trong hầm mỏ, cho tuổi từ 20 đến 400 triệu năm. Về sau ông thu hẹp lại còn 20 đến 40 triệu năm [@england2007].

Các nhà địa chất và sinh học cần nhiều thời gian hơn thế. Năm 1859, trong lần xuất bản đầu tiên của *Nguồn gốc các loài*, Charles Darwin xem xét vùng Weald, một thung lũng ở miền nam nước Anh. Ông ước tính rằng sự bào mòn vùng này đã mất khoảng 300 triệu năm [@darwin1859]. Tiến hóa bằng chọn lọc tự nhiên cần thời gian dài, mà vật lí của Kelvin dường như không cho phép. Các con số của Kelvin dựa trên vật lí trông có vẻ vững chắc, nên phần lớn các nhà vật lí đứng về phía ông.

Nhưng vật lí của ông có hai chỗ hổng. Năm 1895, kĩ sư John Perry chỉ ra rằng bên trong Trái Đất có thể dẫn nhiệt tốt hơn lớp vỏ, chẳng hạn nhờ dòng chảy chậm. Khi đó sự nguội đi kéo dài hơn nhiều, tới hàng tỉ năm [@england2007]. Năm 1896, Henri Becquerel phát hiện ra phóng xạ, và năm 1903, Pierre Curie cùng Albert Laborde thấy rằng rađi tỏa nhiệt không ngừng [@kragh2016]. Đá phóng xạ làm nóng Trái Đất từ bên trong, đồng thời cũng cho biết tuổi của nó. Năm 1913, từ sự phân rã của urani, Arthur Holmes đưa ra tuổi 1,6 tỉ năm [@dalrymple2001]. Các con số tuổi cứ thế tăng dần cho tới kết quả của Patterson, @fig:str-age-history.

::: figure fig:str-age-history {fig=a1-07-age-history width=1}
Các ước tính tuổi Trái Đất và thời gian Mặt Trời đã sáng, theo năm đưa ra ước tính, trên thang lôgarit của thời gian. Thời gian của Darwin cho vùng Weald (1859) [@darwin1859]. Các tuổi của Kelvin cho Mặt Trời và cho Trái Đất nguội dần (1862), cùng khoảng giá trị về sau của ông (1897) [@thomson1862sun; @england2007]. Holmes (1913) [@dalrymple2001]; Patterson (1956) [@patterson1956]; những hạt cổ nhất của Hệ Mặt Trời (2012) [@connelly2012]. Các thanh cho thấy khoảng giá trị mà tác giả đưa ra.
:::

Phóng xạ cứu được tuổi Trái Đất, nhưng không cứu được Mặt Trời. Năm 1905, Rutherford đề xuất rằng chỉ vài phần triệu rađi trong Mặt Trời là đủ giữ cho nó sáng [@kragh2016]. Nhưng rađi phân rã với chu kì bán rã 1600 năm, và phổ Mặt Trời không cho thấy dấu vết nào của nó. Mặt Trời cần một nguồn giàu năng lượng gấp một triệu lần than trên mỗi kilôgam, lại phải làm từ những nguyên tố phổ biến trong các ngôi sao.

## Eddington và khối lượng nguyên tử

Năm 1920, Francis Aston cân các nguyên tử bằng khối phổ kế mới của ông. Ông thấy nguyên tử heli có khối lượng 4, theo đơn vị mà ôxi là 16, còn hiđrô là 1,008 [@aston1920]. Như vậy bốn nguyên tử hiđrô nặng 4,032, còn một nguyên tử heli nặng 4,000. Nếu bốn nguyên tử hiđrô kết hợp được thành một nguyên tử heli, khối lượng $4.032 - 4.000 = 0.032$, tức 0,8 phần trăm, sẽ biến mất. Theo $E = mc^2$ (@eq:fst-rest-energy), phần khối lượng ấy sẽ thoát ra dưới dạng năng lượng.

Tháng 8 năm 1920, Arthur Eddington đưa ý tưởng này vào bài diễn văn trước Hiệp hội Anh (British Association) ở Cardiff [@eddington1920]. Giả sử các ngôi sao có một phần là hiđrô đang chậm rãi biến thành heli. Khi đó, theo lời ông, "nếu 5 phần trăm khối lượng của một ngôi sao lúc đầu là các nguyên tử hiđrô đang dần kết hợp thành những nguyên tố phức tạp hơn, thì tổng nhiệt lượng giải phóng sẽ thừa đủ cho nhu cầu của chúng ta, và ta không cần tìm đâu xa hơn nữa nguồn năng lượng của ngôi sao." Với khối lượng đo ngày nay, con số là 0,71 phần trăm chứ không phải 0,8. Mỗi kilôgam hiđrô biến thành heli cho năng lượng $0.0071\, c^2 = \qty{6.4e14}{J/kg}$, gấp 21 triệu lần than. Để cả Mặt Trời cho được $\qty{2.8e13}{J/kg}$, đến nay phải có $2.8 \times 10^{13} / 6.4 \times 10^{14} = 4.4$ phần trăm khối lượng của nó đã biến thành heli. Con số này gần với 5 phần trăm của Eddington.

@fig:str-timescales đặt ba nguồn cạnh nhau, mỗi nguồn ứng với thời gian nó có thể nuôi Mặt Trời ở công suất hiện nay.

::: figure fig:str-timescales {fig=a1-07-timescales width=1 interactive=str-timescales}
Mỗi nguồn có thể giữ Mặt Trời sáng ở công suất hiện nay trong bao lâu, trên thang lôgarit của thời gian tính bằng năm. Mặt Trời bằng than chỉ kéo dài vài nghìn năm (@ex:str-coal), Mặt Trời co lại kéo dài vài chục triệu năm (@ex:str-kh). Phản ứng nhiệt hạch hiđrô thành heli trong một phần mười khối lượng kéo dài khoảng 10 tỉ năm. Để so sánh, hình đánh dấu tuổi của Trái Đất và của những hạt cổ nhất trong Hệ Mặt Trời, từ 4,5 đến 4,6 tỉ năm [@connelly2012].
:::

Eddington biết năng lượng có thể đến từ đâu, nhưng không biết bằng cách nào. Hai proton đẩy nhau, và ở nhiệt độ của lõi, chúng dường như chuyển động quá chậm để chạm được vào nhau. Câu trả lời đến từ vật lí lượng tử, và từ Hans Bethe năm 1939 [@bethe1939]. Mục tiếp theo đi theo các phản ứng ấy.

::: check chk:str-energy-source
1. Trong @eq:str-isochron, hệ số góc của đường thẳng bằng bao nhiêu với vật thể mới hình thành cách đây ít lâu, khi $t$ gần bằng không?
2. Vì sao chì của thiên thạch sắt đánh dấu điểm đầu của đường thẳng?
3. Than cho $\qty{3e7}{J/kg}$. Như vậy mỗi nguyên tử cacbon cho bao nhiêu năng lượng, tính bằng jun và bằng electronvôn? Lấy khối lượng nguyên tử cacbon là $12\,m_\mathrm{u}$.
4. Thời gian Kelvin-Helmholtz thay đổi thế nào nếu ngôi sao có cùng khối lượng và bán kính nhưng sáng gấp mười lần?
5. Vì sao ở thế kỉ mười chín không thể thấy được Mặt Trời co lại $\qty{74}{m}$ mỗi năm?
6. Mỗi giây Mặt Trời biến bao nhiêu khối lượng thành năng lượng?
:::
