---
title: Quan niệm sai
source: content/M1-mechanics/03-newtons-laws/08-newton-misconceptions.md
source_hash: "a6c46b81"
translator: agent:m1ch03
reviewed_by: ""
---

Trước khi học vật lí, phần lớn học sinh và sinh viên có những ý nghĩ về lực rất gần với thuyết xung lực (impetus) của thời Trung Cổ. Các bài kiểm tra viết và các cuộc phỏng vấn đã gặp cùng những ý nghĩ đó ở nhiều nước và ở nhiều lứa tuổi [@halloun1985; @hestenes1992; @thornton1998]. Nhiều người vẫn giữ chúng sau khóa học, ngay cả khi họ thuộc lòng ba định luật. Mỗi khung dưới đây nêu quan niệm, giải thích vì sao nó sai, và đưa ra một phép thử. @fig:fci-items vẽ lại bốn tình huống của các bài kiểm tra đó.

::: misconception mis:motion-needs-force (Chuyển động cần có lực)
*Quan niệm.* Một vật chỉ chuyển động khi có lực đẩy nó theo hướng chuyển động. Sau một cú đẩy, vật mang theo một "lực của cú đẩy", lực này cạn dần, rồi vật dừng lại.

*Vật lí.* Sau cú đẩy, không có vật nào đẩy về phía trước nữa. Một thùng hàng trượt trên sàn chịu ba lực: trọng lượng, phản lực pháp tuyến và lực ma sát của sàn, hướng về phía sau. Hợp lực hướng về phía sau, nên thùng chậm dần, như @fig:misconception-motion-needs-force cho thấy. Ma sát càng nhỏ, thùng trượt càng xa, và nếu không có ma sát thì nó không dừng, đúng như @law:newton-first. Lực làm thay đổi vận tốc, chứ không duy trì vận tốc. Phép thử: trên đệm khí, một tàu lượn giữ nguyên tốc độ sau cú đẩy, như ở @fig:air-track-coast. @sec:first-law phát biểu định luật này.
:::

::: figure fig:misconception-motion-needs-force {fig=m1-03-misconception-motion-needs-force width=1}
(a) Hình ảnh sai: một "lực của cú đẩy" hướng về phía trước mà thùng hàng mang theo. (b) Các lực tác dụng lên thùng sau cú đẩy. Chỉ có lực ma sát $\mathbf{F}_f$ nằm ngang, và nó hướng về phía sau, nên tốc độ giảm từ 3 xuống 2 rồi \qty{1}{m/s}.
:::

::: misconception mis:constant-force-constant-speed (Lực không đổi cho tốc độ không đổi)
*Quan niệm.* Lực lớn hơn cho tốc độ lớn hơn, nên một lực không đổi cho một tốc độ không đổi.

*Vật lí.* Theo @eq:second-law, một hợp lực không đổi cho một gia tốc không đổi, và tốc độ tăng đều. Quan niệm này đến từ đời sống hằng ngày, nơi ma sát và lực cản tăng theo tốc độ. Một người đi xe đạp đạp bàn đạp với cùng một lực sẽ đạt tới tốc độ mà ở đó lực cản cân bằng với lực đẩy, rồi đi với tốc độ không đổi và hợp lực bằng không. Tốc độ không đổi đến từ sự cân bằng của hai lực, không phải từ một lực, như ở @fig:force-of-v. Phép thử: trong @lab:cart-second-law, túi kéo với một lực không đổi, và tốc độ của xe tăng đều.
:::

::: misconception mis:truck-pushes-harder (Vật lớn hơn đẩy mạnh hơn)
*Quan niệm.* Khi một xe tải đâm vào một ô tô, xe tải đẩy ô tô mạnh hơn ô tô đẩy xe tải.

*Vật lí.* Hai lực đó là một cặp lực tương tác. Theo @law:newton-third, chúng bằng nhau và ngược chiều tại mỗi thời điểm, như ở @fig:fci-items (a). Tác dụng khác nhau vì khối lượng khác nhau: cùng một lực cho ô tô một gia tốc lớn hơn nhiều. Chương 5 theo dõi va chạm này theo thời gian. Phép thử: gắn một cảm biến lực lên mỗi xe trong hai xe có khối lượng khác nhau, rồi cho chúng va chạm. Hai bản ghi là ảnh qua gương của nhau. @sec:third-law phát biểu định luật này.
:::

::: misconception mis:pair-cancels (Hai lực của một cặp triệt tiêu nhau)
*Quan niệm.* Hai lực của một cặp lực tương tác bằng nhau và ngược chiều, nên chúng triệt tiêu nhau và không gì chuyển động được. Con ngựa không thể kéo cỗ xe.

*Vật lí.* Hai lực của một cặp tác dụng lên hai vật khác nhau, và các lực chỉ triệt tiêu nhau khi chúng tác dụng lên cùng một vật. Để tìm chuyển động của cỗ xe, chỉ cộng các lực tác dụng lên cỗ xe. Lực kéo về phía trước của dây có thể lớn hơn lực ma sát lên cỗ xe, và khi đó cỗ xe tăng tốc, như ở @fig:horse-and-cart. Phép thử: với mỗi lực trong một giản đồ lực, hãy nêu tên vật tác dụng lực đó. Lực cùng cặp với nó tác dụng lên vật kia, nên không có mặt trong giản đồ. @sec:free-body-diagrams cho thấy cách tách hai vật ra.
:::

::: misconception mis:normal-force-weight-pair (Phản lực pháp tuyến cùng cặp với trọng lượng)
*Quan niệm.* Mặt bàn đẩy quyển sách lên vì quyển sách đè xuống bằng trọng lượng của nó. Vậy phản lực pháp tuyến và trọng lượng là một cặp lực tương tác của định luật 3, và chúng luôn bằng nhau.

*Vật lí.* Cả hai lực cùng tác dụng lên quyển sách, nên chúng không phải một cặp. Lực cùng cặp với trọng lượng là lực hút của quyển sách lên Trái Đất. Lực cùng cặp với phản lực pháp tuyến là lực đẩy của quyển sách lên mặt bàn. Một quyển sách nằm yên có $F_N = mg$ vì nó không có gia tốc, như ở @fig:fci-items (b), chứ không phải vì định luật 3. Trong thang máy đang tăng tốc đi lên, $F_N = m(g + a)$ lớn hơn $mg$, như ở @ex:lift-scale và @fig:fci-items (c). @sec:weight-and-normal-force cho thêm các trường hợp khác. Phép thử: đứng trên một cân sức khỏe trong thang máy và đọc số khi thang máy bắt đầu chạy và khi dừng. @sec:third-law nêu các cặp lực, và @sec:free-body-diagrams tìm $F_N$ từ định luật 2.
:::

::: misconception mis:rest-means-no-force (Vật đứng yên không chịu lực nào)
*Quan niệm.* Một quyển sách trên bàn không chuyển động, nên không có lực nào tác dụng lên nó. Cái bàn chỉ chặn nó lại, và việc chặn không phải là một lực.

*Vật lí.* Trọng lượng của quyển sách luôn tác dụng, và cái bàn đẩy lên với $\mathbf{F}_N$. Hợp lực bằng không, chứ không phải từng lực bằng không. Cái bàn không cứng tuyệt đối: nó võng xuống một chút, như một lò xo, và đẩy ngược lại. Một quyển sách nặng hơn làm nó võng nhiều hơn. Một lỗi gần với lỗi này xảy ra ở đỉnh của một cú ném thẳng đứng, nơi $v = 0$ trong một khoảnh khắc: trọng lượng vẫn tác dụng, và gia tốc là $g$ hướng xuống, như ở @fig:fci-items (d). Phép thử: chiếu một bút laser vào một gương nhỏ đặt trên bàn, và quan sát vệt sáng trên tường dịch chuyển khi có người tì lên bàn. @sec:first-law và @sec:free-body-diagrams xét các vật đứng yên.
:::

::: figure fig:fci-items {fig=m1-03-fci-items width=1}
Bốn tình huống từ các bài kiểm tra về lực và chuyển động. (a) Một xe tải và một ô tô va chạm: hai lực của cặp bằng nhau và ngược chiều. (b) Một quyển sách nằm yên trên bàn: $\mathbf{F}_g$ và $\mathbf{F}_N$ tác dụng lên cùng một vật, nên chúng không phải một cặp. (c) Một người \qty{60}{kg} trong thang máy tăng tốc đi lên với \qty{2.0}{m/s^2}: $F_N = \qty{709}{N}$ lớn hơn $F_g = \qty{589}{N}$. (d) Một quả bóng ở đỉnh của một cú ném thẳng đứng: $v = 0$, và trọng lượng là lực duy nhất.
:::
