---
title: Vùng biến dạng và túi khí
source: content/S15-energy-momentum-and-rotation/06-impulse-and-crashes/03-imp-crashes.md
source_hash: "0b208d6b"
translator: agent
reviewed_by: ""
---

Trong thử nghiệm va chạm, người ta cho một ô tô mới đâm vào khối bê tông trong khi các máy quay ghi hình. Đầu xe gập lại như một tờ giấy, còn khoang hành khách phía sau vẫn nguyên vẹn. Các kĩ sư thiết kế để đầu xe bẹp lại theo cách này. Mục này dùng số liệu ghi được từ một thử nghiệm thật và định lí biến thiên động lượng ở @sec:imp-impulse. Hai thứ đó cùng cho thấy vì sao ô tô bẹp lại bảo vệ được người bên trong.

## Xung gia tốc va chạm từ một thử nghiệm thật

Bản ghi lấy từ thử nghiệm 10146 của NHTSA, cơ quan an toàn giao thông đường bộ của Hoa Kỳ [@nhtsa10146]. Chiếc Toyota Camry đời 2018, khối lượng \qty{1719}{kg}, đâm vào tường chắn cứng với tốc độ \qty{57.09}{km/h}, tức $v_\text{initial} = \qty{15.86}{m/s}$. Bốn gia tốc kế được gắn trên thanh ngang của ghế sau, bên trong khoang hành khách. Bộ dữ liệu cho số đọc của chúng sau mỗi mili giây. Ta chọn chiều dương hướng về phía trước, nên vụ va chạm cho gia tốc âm. @fig:imp-crash-pulse (a) vẽ số đọc của cảm biến chính bên phải, với một dải xám bao trọn cả bốn cảm biến. Đồ thị gia tốc của ô tô theo thời gian trong vụ va chạm được gọi là *xung gia tốc va chạm*.

Xung này đi xuống rất nhanh tới đỉnh \qty{-388}{m/s^2} lúc \qty{0.066}{s}, và gần như kết thúc trước \qty{0.10}{s}. Sau thời điểm đó, độ lớn của gia tốc luôn nhỏ hơn $3g$.

Làm thế nào để tìm độ thay đổi vận tốc từ đồ thị này? @sec:snd-changing-force đã cho thấy đó là diện tích dưới đồ thị gia tốc theo thời gian. Mỗi số đọc được coi là giữ nguyên trong \qty{1}{ms}, nên diện tích là một dãy dải mỏng. Diện tích của một dải là gia tốc của dải đó nhân với \qty{0.001}{s}. Cộng 201 dải từ $t = 0$ tới cuối bản ghi, bạn được $\Delta v = \qty{-18.32}{m/s}$. Việc này giống như đếm các ô vuông dưới đường cong, nhưng máy tính đếm thay cho ta.

Bốn cảm biến không đọc giống hệt nhau. Chúng cho $\Delta v$ từ \qty{-17.91}{m/s} đến \qty{-18.40}{m/s}, tức có độ lớn từ \qty{64.5}{km/h} đến \qty{66.2}{km/h}. Độ chênh này quyết định độ bất định của kết quả.

Độ lớn của $\Delta v$ lớn hơn tốc độ va chạm \qty{15.86}{m/s}, vì ô tô không chỉ dừng lại. @fig:imp-crash-pulse (b) bắt đầu từ \qty{15.86}{m/s} và cộng thêm từng dải một. Vận tốc về không lúc \qty{0.074}{s}, và ở cuối bản ghi $v_\text{final} = \qty{-2.5}{m/s}$. Ô tô đã nảy lại khỏi tường chắn. Cũng như với quả bóng ở @ex:imp-bounce, nảy lại cần độ thay đổi vận tốc lớn hơn dừng lại.

::: figure fig:imp-crash-pulse {fig=s15-06-crash-pulse width=1}
Xung gia tốc va chạm của chiếc Camry, với chiều dương hướng về phía trước. (a) Gia tốc đo bởi cảm biến chính bên phải, và một dải xám bao trọn cả bốn cảm biến. Diện tích tô màu là độ thay đổi vận tốc, và hình chữ nhật nét đứt trên khoảng \qty{0.10}{s} có cùng diện tích. (b) Vận tốc tìm được bằng cách cộng các dải. Vận tốc đi qua không và kết thúc ở dưới không, vì ô tô nảy lại.
:::

::: example ex:imp-camry (Gia tốc trung bình của chiếc Camry)
Tìm gia tốc trung bình của chiếc Camry trong vụ va chạm ở @fig:imp-crash-pulse, tính theo đơn vị $g$. So sánh gia tốc đó với đỉnh.

Dữ kiện: $\Delta v = \qty{-18.32}{m/s}$ từ các dải; $\Delta t = \qty{0.10}{s}$, độ dài xung, đọc trên đồ thị, chính xác tới khoảng \qty{0.01}{s}; gia tốc đỉnh \qty{-388}{m/s^2}; $g = \const{g}$.

Ước lượng: thay đổi \qty{18}{m/s} trong \qty{0.1}{s} là \qty{180}{m/s^2}, khoảng $18g$.

*Gia tốc trung bình.* Gia tốc thay đổi nhiều trong xung, nên @eq:acc-definition cho giá trị trung bình trong khoảng $\Delta t$:
$$ a = \frac{\Delta v}{\Delta t} = \frac{\qty{-18.32}{m/s}}{\qty{0.10}{s}} = \qty{-183.2}{m/s^2} . $$

*Theo đơn vị $g$.* Chia cho $g$:
$$ \frac{a}{g} = \frac{\qty{-183.2}{m/s^2}}{\const{g}} = -18.67 . $$
Vậy gia tốc trung bình khoảng $19g$, hướng về phía sau. Thời gian chỉ biết chính xác tới khoảng 10 phần trăm, nên kết quả là $19g \pm 2g$ (@sec:msr-how-sure). Bốn cảm biến cho từ $18{,}3g$ đến $18{,}8g$, nằm gọn trong khoảng này.

*Đỉnh.* Đỉnh \qty{-388}{m/s^2} có độ lớn $39{,}6g$, khoảng gấp đôi giá trị trung bình. Ba cảm biến còn lại có đỉnh cao hơn, tới $47g$.

Đơn vị: mét trên giây chia cho giây là m/s². Một giá trị tính bằng m/s² chia cho $g$ tính bằng m/s² thì không có đơn vị.

Kiểm tra: kết quả khớp với ước lượng, và giá trị trung bình nhỏ hơn đỉnh, đúng như phải thế. Hình chữ nhật nét đứt ở @fig:imp-crash-pulse (a), cao $19g$ trên khoảng \qty{0.10}{s}, có diện tích gần bằng diện tích của xung.
:::

## Cùng độ biến thiên động lượng, thời gian dài hơn

Bây giờ hãy nghĩ tới một người \qty{70}{kg} ngồi ở ghế trước của chiếc Camry. Ta dùng định lí biến thiên động lượng ở @sec:imp-impulse, @eq:imp-theorem. Xung lượng của hợp lực lên người đó bằng độ biến thiên động lượng của người đó, $F_\text{avg} \Delta t = \Delta p$. Vậy hợp lực trung bình tác dụng lên người đó là
$$ F_\text{avg} = \frac{\Delta p}{\Delta t} . $$
Người đó phải mất hết động lượng hướng về phía trước. Vậy $\Delta p$ do khối lượng của người và tốc độ va chạm quyết định. Chỉ còn $\Delta t$ là có thể chọn, và thời gian dài hơn cho lực trung bình nhỏ hơn. Đây là câu trả lời cho câu hỏi ở khung Dự đoán đầu chương.

Ghế đỡ lấy trọng lượng của người đó, nên các lực hướng lên và hướng xuống cân bằng nhau. Khi đó hợp lực là lực kéo của dây an toàn về phía sau, cùng một phần nhỏ từ ghế.

::: example ex:imp-person (Người dừng lại trong 0,10 s và trong 0,010 s)
Người \qty{70}{kg} ngồi trong chiếc Camry, chuyển động cùng xe với tốc độ va chạm, @fig:imp-ex-person. Tìm hợp lực trung bình lên người đó khi người dừng lại trong \qty{0.10}{s}, nhờ dây an toàn giữ. Rồi tìm hợp lực đó khi người không thắt dây và bị vô lăng chặn lại trong \qty{0.010}{s}. Chọn chiều dương hướng về phía trước.

Dữ kiện: $m = \qty{70}{kg}$; $v_\text{initial} = \qty{15.86}{m/s}$; $v_\text{final} = 0$; $\Delta t = \qty{0.10}{s}$ và \qty{0.010}{s}; $g = \const{g}$.

Ước lượng: động lượng khoảng $\qty{70}{kg} \times \qty{16}{m/s} = \qty{1120}{kg m/s}$. Để mất động lượng này trong \qty{0.1}{s} cần lực khoảng \qty{11000}{N}.

*Độ biến thiên động lượng.* Trước va chạm, người đó có
$$ p_\text{initial} = m v_\text{initial} = \qty{70}{kg} \times \qty{15.86}{m/s} = \qty{1110}{kg m/s} , $$
còn sau va chạm thì $p_\text{final} = 0$. Vậy $\Delta p = p_\text{final} - p_\text{initial} = \qty{-1110}{kg m/s}$.

*Hợp lực trung bình.* Khi có dây an toàn,
$$ F_\text{avg} = \frac{\Delta p}{\Delta t} = \frac{\qty{-1110}{kg m/s}}{\qty{0.10}{s}} = \qty{-11100}{N} \approx \qty{-11.1}{kN} . $$
Khi không có dây, cùng độ biến thiên động lượng đó trong \qty{0.010}{s} cần $F_\text{avg} = \qty{-1110}{kg m/s} / \qty{0.010}{s} = \qty{-111000}{N} \approx \qty{-111}{kN}$. Cả hai lực đều âm: chúng hướng về phía sau, ngược chiều chuyển động.

*So với trọng lượng.* Trọng lượng của người đó là $m g = \qty{70}{kg} \times \const{g} = \qty{686.7}{N}$. Vậy lực trung bình gấp khoảng 16 lần trọng lượng khi có dây an toàn, và gấp khoảng 160 lần khi không có dây.

Đơn vị: kg m/s chia cho s là kg m/s², tức niutơn.

Kiểm tra: thời gian ngắn hơn mười lần cho lực lớn hơn mười lần, và hai lần dừng có cùng xung lượng \qty{-1110}{N s}. Với lực không đổi, người đó đi được $\tfrac{1}{2} v_\text{initial} \Delta t$ trong lúc dừng lại (@sec:acc-area). Quãng đường đó là \qty{0.79}{m} khi có dây an toàn và \qty{7.9}{cm} khi không có dây. Đầu chiếc Camry bị ép ngắn khoảng nửa mét, và dây an toàn cũng giãn ra một chút, nên \qty{0.79}{m} là quãng đường hợp lí.
:::

::: figure fig:imp-ex-person {fig=s15-06-ex-person width=0.9}
Người ở @ex:imp-person, với chiều dương hướng về phía trước. Trước khi dừng, động lượng $\mathbf{p}$ của người hướng về phía trước. (a) Dây an toàn kéo người về phía sau trong khi đầu xe bẹp lại. (b) Không có dây an toàn, người lao tiếp về phía trước tới khi vô lăng chặn lại, trong thời gian ngắn hơn nhiều.
:::

@fig:imp-pulse vẽ hai lần dừng dưới dạng đồ thị lực theo thời gian. Hai xung có cùng diện tích, tức xung lượng \qty{-1110}{N s}, nhưng xung ngắn sâu gấp mười lần. Xung thật không có đỉnh phẳng, nên hình vẽ mỗi xung với đỉnh gấp đôi giá trị trung bình, như với chiếc Camry. Trong hình động, một thanh trượt kéo giãn xung theo thời gian, và bạn thấy đỉnh hạ xuống trong khi diện tích giữ nguyên.

::: figure fig:imp-pulse {fig=s15-06-pulse width=0.9 interactive=imp-pulse}
Hai đồ thị lực theo thời gian của người ở @ex:imp-person, với chiều dương hướng về phía trước. Các diện tích tô màu bằng nhau. Lần dừng trong \qty{0.010}{s} cần lực lớn gấp mười lần lần dừng trong \qty{0.10}{s}. Các đường nét đứt đánh dấu lực trung bình.
:::

Đó chính là nhiệm vụ của đầu xe. **Vùng biến dạng** là phần đầu hay đuôi ô tô, được chế tạo để gập lại có kiểm soát khi va chạm. Khi vùng này gập lại, khoang hành khách dừng lại trong thời gian dài hơn và trên quãng đường dài hơn [@urone2022, Section 8.2]. Vì thế lực lên khoang xe và lên những người thắt dây an toàn bên trong nhỏ hơn. @eq:kpe-braking kể cùng câu chuyện đó bằng năng lượng: với cùng động năng, quãng đường dừng dài hơn nghĩa là lực nhỏ hơn.

Nhiều người nghĩ rằng ô tô càng cứng càng an toàn, vì ô tô cứng ít bị hư hại hơn. Nhưng ô tô không bẹp lại sẽ dừng trong thời gian ngắn hơn nhiều. Người bên trong vẫn có cùng độ biến thiên động lượng, nên lực lên họ lớn hơn nhiều. Lớp kim loại bị bẹp là cái giá của lực nhỏ hơn: chiếc xe chịu hỏng để con người không bị thương.

## Dây an toàn, túi khí và mũ bảo hiểm

Vùng biến dạng chỉ giúp được những người giảm tốc cùng với khoang xe. Người không thắt dây an toàn vẫn lao về phía trước với tốc độ va chạm, đúng như định luật 1 Newton (@sec:inr-inertia). Trong khi đó, khoang xe dừng lại quanh họ. Rồi vô lăng, bảng đồng hồ hay kính chắn gió chặn họ lại trong khoảng một phần trăm giây, như ở @ex:imp-person. Dây an toàn giữ người vào ghế, nhờ vậy người dừng lại cùng khoang xe, trong thời gian dài như khoang xe. Dây có bản rộng, vắt qua hông và ngực, nên trải lực lên những phần chắc khỏe của cơ thể.

Túi khí cho đầu và ngực thêm thời gian và thêm diện tích, @fig:imp-airbag-helmet (a). Khi va chạm, khí bơm đầy túi phía trước người chỉ trong khoảnh khắc. Khi đầu ép vào túi, khí thoát ra qua các lỗ thoát khí ở hai bên túi. Vì vậy túi xẹp dần và không hất đầu ngược lại. Túi không có lỗ thoát khí sẽ giống như lò xo và làm đầu nảy lại. Mà nảy lại thì cần xung lượng lớn hơn dừng lại. Túi có lỗ thoát khí cho đầu dừng lại trên quãng đường dài hơn, trong thời gian dài hơn, và trải lực ra khắp mặt.

Mũ bảo hiểm làm cùng việc đó cho cái đầu đập xuống mặt đường, @fig:imp-airbag-helmet (b). Lớp vỏ cứng bên ngoài trải lực của cú va đập ra một vùng rộng của lớp bên dưới. Lớp đó là lớp xốp dày, bị nén lại khi đầu lún vào. Đầu dừng lại dần trên bề dày lớp xốp bị nén, không dừng ngay, nên lực trung bình lên đầu nhỏ hơn. Lớp xốp bị nén không phồng trở lại, nên mũ đã chịu cú va đập mạnh không còn bảo vệ đầu tốt như trước.

::: figure fig:imp-airbag-helmet {fig=s15-06-airbag-helmet width=1}
Hai cách làm cho lần dừng của cái đầu dài hơn và êm hơn, vẽ theo hình cắt. (a) Đầu ép vào túi khí, và khí thoát ra qua các lỗ thoát khí. (b) Trong mũ bảo hiểm, vỏ cứng trải cú va đập ra, và lớp xốp bị nén lại bên dưới.
:::

Dây an toàn, túi khí và mũ bảo hiểm có điểm gì chung? Mỗi thứ làm $\Delta t$ dài hơn với cùng $\Delta p$, và mỗi thứ trải lực ra trên một diện tích lớn hơn của cơ thể. Lực trung bình chưa nói hết mọi điều. Lực đỉnh lớn hơn lực trung bình, với chiếc Camry là khoảng gấp đôi. Và chấn thương phụ thuộc vào lực lên từng phần của cơ thể, chứ không phụ thuộc vào tổng lực.

Chương 7 theo dõi hai vật va vào nhau, chẳng hạn hai ô tô, bằng động lượng của cả hai vật. Tập M1 Cơ học, Chương 5, dùng chính thử nghiệm va chạm này ở trình độ đại học. Tập B1, Chương 3, xem xét những cú nảy và cây vợt trong đời sống hằng ngày.

::: check chk:imp-crashes
1. Ô tô đâm vào tường với tốc độ \qty{10}{m/s} và dừng lại trong \qty{0.080}{s}. Tìm gia tốc trung bình của ô tô theo đơn vị $g$.
2. Vì sao độ lớn của độ thay đổi vận tốc của chiếc Camry lại lớn hơn tốc độ va chạm?
3. Người ở @ex:imp-person dừng lại trong \qty{0.20}{s} thay vì \qty{0.10}{s}. Tìm hợp lực trung bình lên người đó.
4. Vì sao túi khí có lỗ thoát khí?
5. Một người bạn nói rằng ô tô có đầu xe cứng an toàn hơn ô tô bẹp lại khi va chạm. Bạn sẽ nói gì với người bạn đó?
:::
